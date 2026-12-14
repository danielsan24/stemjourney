---
exp_id: LO+4
code: LO+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Five-and-One Bead Counter"
tier: optional
week: null
arc: 6
branches_from: LO-1
row: R12
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 40, 9-12: 45}
print_hours: 1.6
filament_grams: 47
mass_model: corrected
mass_at_risk: true
source_candidates: [CAND-396]
licence_provenance: redesign-from-concept
status: prepared
---

# LO+4 — The Five-and-One Bead Counter

## 1. Concept
On a bead counter, each rod is one place (ones, tens, hundreds), and when a rod is full you swap its beads for one bead on the next rod: regrouping, the same "carry" we write in sums.
- **6–8:** each lower bead is worth 1 and the upper bead is worth 5; when you need 10 on the ones rod, you clear it and push up one bead on the tens rod instead.
- **9–12:** a rod with one 5-bead and four 1-beads can show 0–9, exactly one digit. Moving to the left multiplies the place value by 10. Adding with carries on the counter is the same process as written column addition, and with practice it is faster than pencil.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | receives the closed, glued counter (the adult threaded every bead before the session); shows numbers 1–20 called out by the adult, makes 9 + 1 and 4 + 1 with a "swap" | builds the counter (threads beads while the adult counts each rod's 5 beads out and back); shows 4-digit numbers; adds 3 two-digit sums and 2 three-digit sums with carries; races a partner doing the same sums with pencil |
| reading | read-aloud by the adult | reads alone |
| steps the child does | numbers 1–20; two swaps | numbers + 5 sums + race |
| prediction form | pick a picture: what 9 + 1 looks like on the counter | sentence + reason: "To add 47 + 38 I will need to carry __ times because…" |
| why-it-works | contrast picture: ten beads crowded on one rod vs one bead on the tens rod + ≤ 2 sentences | Claim–Evidence–Reasoning comparing the counter's moves with the written sum |

## 3. Pedagogical devices used
- **POE:** predict the swaps → move beads → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** counter moves vs written columns.
- **Productive failure:** Teo tries to show 10 on the ones rod and runs out of beads; the "swap to the next rod" is the fix (introduced MS-1).
- **Dialogic prompts:** "Why is there no bead for ten on the ones rod?", "Where do we 'carry the one' on paper?"
- **Guided-discovery fading:** numbers called by the adult first, then the child chooses sums.

## 4. Builds on
- **Earlier episodes:** LO-1 (counting in a cycle: after Z comes A; after 9 comes 0 and a carry); MS-1 (counting and comparing).
- **Prerequisites for an optional entry:** LO-1 done. Skill: counting round and starting again, recapped in one box.

## 5. Episode premise
Signor Aldo shows the children an old wooden bead counter from his travels and adds up the building's recycling count faster than Mira's calculator. The children print a five-and-one bead counter and learn to "swap" beads. Side-quest off The Secret Wheel. Full premise: `content/LO+4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** numbers 0–9 fit on one rod (5-bead + 1-beads); 10 appears as one bead on the tens rod and an empty ones rod. Sums with carries take one extra move per carry. After a few tries, 9–12 children often match or beat pencil on two-digit sums.
- **Designed expected failure (productive failure):** running out of beads at 10.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| beads slide by themselves | rods too smooth; frame tilted | lay the counter flat; each rod has a slight friction ridge; one tape turn on the rod (adjustable) |
| beads won't move | bead bore tight on the skewer | use the M or L bead bore (S/M/L strip) |
| frame comes apart | snap joints not fully home | press until both clicks; the adult adds a drop of white glue once fitted; if a joint opens, the adult takes the counter back, re-seats it and re-glues it before the child uses it again |
| confusion over which beads count | beads not touching the bar | the rule: only beads pushed against the middle bar count |
| lose track in long sums | too many moves | say each digit aloud; work right to left as on paper |

## 7. Time
- **Printing:** ≈ 1.6 h, ≈ 47 g on the corrected mass model (plan below). Under the 4 h cap and inside the 72 g / 3.6 h design margin, so it can stand in for LO-2 in week 44 on a 6–8 path.
- **Mass plan (corrected model, re-planned in SET round 2; the pre-correction 70 g / 3.3 h would be ≈ 88 g / 4.0 h, and the first design's solid 160 × 20 × 15 rails alone come to ≈ 44 g on the corrected model).** Four rods (ones, tens, hundreds, thousands: 0–9999, still every 4-digit number the 9–12 track uses) instead of five. Per part, 0.85 mm skin + 20 % infill, 8 mm³/s, + 0.15 h per plate (`tools/check_mesh.py` model on the part outlines; CAD must confirm):
  - frame halves ×2: 130 × 16 × 12 U-channel rails (walls 1.6 mm, structural) with 4 rod sockets each and snap-fit side posts: ≈ 12 g, 0.3 h each.
  - reckoning bar: 130 × 10 × 6: ≈ 5.5 g, 0.15 h.
  - beads ×20 (4 upper, 16 lower), bicone Ø 18 × 12 unchanged: ≈ 0.9 g each, ≈ 18 g, 0.5 h.
  - total ≈ 47 g, ≈ 1.3 h of printing + 2 plates ≈ 1.6 h (≤ 72 g, ≤ 3.6 h).
- **Family session:** 6–8: 40 min; 9–12: 45 min.
- **Adult prep:** 10 min (6–8: 20 min): cut 4 skewers to 110 mm (points removed). For 6–8, before the session the adult threads all 20 beads (1 upper + 4 lower per rod), closes the frame and glues it, and lets the glue set (≈ 1 h, or the evening before); the child starts from the closed counter. For 9–12, insert rods into one frame half and keep the beads in a lidded pot; the adult counts each rod's 5 beads out to the child and checks them back before the frame is closed.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| frame halves (×2) | top and bottom U-channel rails 130 mm long with 4 rod sockets each; snap-fit side posts | 130 × 16 × 12 each | PLA | rod sockets for skewers Ø 3–4 mm + tape shim |
| reckoning bar | middle bar dividing the 5-beads from the 1-beads; place labels "1, 10, 100, 1000" embossed above each rod and a dot marking the ones rod | 130 × 10 × 6 | PLA | — |
| beads (×20) | bicone beads Ø 18 × 12 (4 upper "5" beads with a ring groove; 16 lower "1" beads plain), captive on the rods once the frame is closed | Ø 18 × 12 | PLA | bead bore S/M/L for skewers |

All parts print without supports (bicone beads have 45° faces). Upper and lower beads differ by a groove, not colour alone. Beads are under 30 mm but are captive on the rods inside the closed, glued frame. Walls ≥ 1.6 mm on the frame.

**Home kit:** 4 wooden skewers (adult-cut, points removed); white glue; pencil and paper.

**Top-up:** none (the source's craft sticks, dowels and glue gun are replaced by a printed snap frame and skewers; no hot glue).

## 9. Safety notes (feeds the Grown-up check)
- **Small parts (rule 21, F13):** beads are 18 mm (under 30 mm), so beads are captive before the child receives the counter. 6–8: the adult threads all 20 beads, closes and glues the frame before the session; the 6–8 child never handles a loose bead. 9–12: the child may thread with the adult present, the adult counting each rod's 5 beads out of a lidded pot and checking the count before the frame is closed and glued. Younger children in the house: loose beads before assembly are a choking hazard; the adult threads at a table, away from toddlers, and keeps spare beads in a lidded pot; a finished counter has no loose parts.
- **Tools (F14):** the adult cuts skewers and removes points.
- **Heat (F3):** no glue gun; white glue only.
- **Magnets, chemicals, water, pressure, batteries, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** cuts rods; for 6–8 threads all beads, closes and glues the frame before the session; for 9–12 counts beads out and back; glues the closed frame; calls out numbers (6–8); asks "why is there no bead for ten?"
- **What the child does:** 6–8: receives the closed counter, shows numbers, swaps, explains. 9–12: threads beads (adult counting), shows numbers, swaps, adds, races, explains.
- **Clean-up:** none once closed; keep on a shelf.

## 10. Curriculum fit
- **Indicazioni Nazionali:** mathematics — place value, the decimal system, addition with carrying, mental calculation strategies; history and cultures of calculation.
- **NGSS (K–6 practices):** using mathematics and computational thinking; developing and using models. (Mathematics standards: place value and addition, grades 1–4.)

## 11. Licence provenance
- Source candidate CAND-396: Toronto Metropolitan University abacus site, "Popsicle-stick abacus" by Edward Barinque (https://www.ee.torontomu.ca/~elf/abacus/popsicle-abacus.html), licence not stated; iknowit blog (https://www.iknowit.com/blog/make-your-own-abacus.html), ©.
- **Redesign from concept: no geometry, text or images copied.** The 1-and-5 bead counter is a centuries-old public tool; the snap frame, reckoning bar and bicone beads are original designs.
