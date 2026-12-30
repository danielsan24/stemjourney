---
exp_id: EM+4
code: EM+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "Leaves That Push Apart"
tier: optional
week: null
arc: 4
branches_from: EM-1
row: R05
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 0.8
filament_grams: 25.6
source_candidates: [CAND-086]
licence_provenance: redesign-from-concept
status: prepared
---

# EM+4: Leaves That Push Apart (activity card)

English only, six pages (`pages.json`). The words to print are in `contract.json`.

## 1. What the card does
A printed plastic lid lies on a clear pot, the lower part of a drinks bottle. On the lid is a square of foil; under it a bent paper clip hangs down as a hook with two thin foil leaves. A second, whole bottle comes slowly down towards the foil: first as it is, then rubbed.

- **Question:** Can a plastic bottle move foil leaves without touching them? Not rubbed, or rubbed?
- **Result:** not rubbed, the leaves hang still. Rubbed, they push apart while the bottle is still above the foil, and fall back when it goes away.
- **Idea:** the − on the bottle pushes − in the foil down the wire into both leaves. Both have too much −, and charges of the same kind push each other apart.
- **One thing to change:** the bottle is rubbed, or not.
- **9–12, go further:** rubbed bottle near, one finger on the foil and off again, bottle away: the leaves open and stay open. In the model in about 17 of 20 homes.

The title says that leaves can push apart; it does not say which bottle does it, or whether it has to touch.

## 2. Steps (pages 4 and 5)
Before (grown-up): cut and tape the pot, rinse the whole bottle on the outside, pour out any water that got inside and let it dry in the air, bend the paper clip and put it in the lid; do both tests once the day before.
1. Cut a foil square of 7 × 7 cm and two leaves of ½ × 7½ cm. Ages 6–8: the grown-up cuts. Ages 9–12: the child cuts with round-tip scissors, with a grown-up beside them.
2. Make a small hole (about 2 mm) in each leaf with the tip of a pencil, on a folded paper towel, ½ cm from one end. Stroke the leaves flat.
3. The clip is in the lid (grown-up). Lay the foil on the raised square, over the wire; tape its left and right side.
4. The grown-up holds the lid at table height, a little above the table, so that the leaves hang free; the child slips both leaves on the hook, or the grown-up does it. The child blows gently from an arm's length: both must swing freely.
5. Lid on the pot, taped in three places. Sit where LOOK can be read.
6. Guess first.
7. **Not rubbed:** hold the bottle by its neck, lying, as high as your head, at arm's length, away from the face; bring it down slowly; stop when the leaves move, or one finger above the foil. Leaves that only swing: wait until they hang still. Three times. Hard to hold: the grown-up brings the bottle down, the child watches and says stop.
8. Two big steps away: rub the bottle all round with dry paper towel, 30 strokes.
9. **Rubbed:** the same test, three times, without rubbing again. Leaves still apart with the bottle high: touch the foil once, or the grown-up does it.

**Hands:** one hand on the neck, the other rubs. The pot is taped to the table, so nobody has to hold it.

## 3. How sure is the effect (`model.py`, `expected.md`)
4000 simulated homes per row; charge, humidity, bottle, rubbing, foil, cutting width, friction, distance and old charge vary at once. "Clear": three tries each; the leaves visibly open (8 mm) at least twice with the rubbed bottle and at most once with the other.

| arrangement | first go | after the help rows |
|---|---|---|
| **this card** | **88 %** | **99 %** |
| prepared design: one straw, leaves 8 × 40 mm, foil disc 4 cm | 14 % | 42 % |
| three straws side by side instead of the bottle | 71 % | 97 % |
| leaves 1 cm wide | 84 % | 99 % |
| leaves of foil folded double | 81 % | 98 % |
| the bottle not rinsed first | 54 % | 94 % |
| this card on a damp day (60 to 75 %) | 39 % | 62 % |

- Rubbed bottle one finger above the foil: 29 mm between the tips in the middle home (0 to 42 mm, 5 % to 95 %).
- The leaves first move when the bottle is 11 cm above the foil in the middle home; in half of the homes at 5 to 18 cm. So the child comes down slowly and stops at the first movement. There the foil has 1.5 to 2.4 kV, too little to leak from its edges, and the leaves fall back.
- The bottle must dry in the air after rinsing: rubbing it dry would charge it.
- Charge on a hand-rubbed bottle is the largest unknown (assumed 1.6 to 12.6 µC/m², as in EM+5). Everything is modelled, not bench-tested. The model leaves out the thin pot and lid.

## 4. If it doesn't work
Six rows in `contract.json`. The three that matter: more strokes, a woollen sock or a drier day; leaves smoothed and hung again; bottle or pot wiped and dried in the air.

## 5. Time
Print 0.8 h (slicer estimate). Grown-up: 20 minutes in the days before plus 2 hours of drying, 10 minutes for the trial. Session: 35 minutes for 6–8, 45 minutes for 9–12 with the go-further. Estimates.

## 6. Reuse
No Core part is reused. The card needs nothing from EM-1 (station 21).

## 7. Printing
One part, one plate on every bed. OrcaSlicer, stock profile: **25.6 g, 0.8 h**; the plate loads and slices for the A1, P2S and A1 mini. A1 mini: native fit. Ordinary PLA, 0.20 mm layers, no supports, no brim, nothing to change in the slicer.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| lid | 1 | Ø 120 × 3.2 | closes the pot, keeps the charge in the foil, holds the paper-clip hook; the raised square of 70 × 70 is the size of the foil |

**Needed:** 2 empty plastic drinks bottles, 1.5 or 2 litres, 8 to 11 cm across, one of them smooth and clear; aluminium foil, 10 × 20 cm (twice, with the trial); 1 bare metal paper clip, about 3 cm long; clear tape; paper towel, 3 sheets, dry; round-tip scissors, 1 pair; sharp kitchen scissors for the grown-up; a ruler; a felt pen; a pencil. **Nice to have:** a clear, straight plastic yoghurt pot or food tub, 8 to 11 cm across and at least 13 cm deep, instead of the cut bottle; a woollen sock or scarf. **Top-up:** none.

Real bottles and paper clips were not measured.

## 9. Safety
| hazard | rule |
|---|---|
| electricity | only charge from rubbing; no battery, plug, socket or jar that collects charge |
| the tick | at most 0.16 mJ in the model, about an eighth of a modest door-handle spark (1.25 mJ: a person of 100 pF at 5 kV); announced first; nobody has to touch; never at face, ears or eyes |
| implants and medical devices | that person does not rub, touch or lift anything: they watch from an arm's length |
| a spark near fumes or gas | away from gas hobs, flames, petrol, solvents, spray cans, wet hand gel |
| electronics | phones, tablets, computers and hearing aids off the table |
| cut plastic | the grown-up cuts with sharp kitchen scissors and puts them away out of the child's reach; the whole cut edge under tape and under the lid; checked before every session; with a clear tub nothing is cut |
| paper clip | small, with wire ends: only the grown-up handles it; it stays under foil and tape; the hook points down, lid at table height, never near a face |
| bottle caps | both in the bin before the session |
| scissors, pencil point | ages 6–8: the grown-up cuts the foil; ages 9–12: the child may cut it, with round-tip scissors, only the foil, with a grown-up beside them; holes on a folded towel on the table, never in the hand; grown-up beside |
| wet floor | drips are wiped up at once |
| broken bits | bin them; stop if the lid cracks, the pot or bottle splits, the clip comes loose or the edge comes out from under the tape |
| under 3 | lid, clip, foil, tape, pot, bottle and broken bits out of reach |

No magnets, heat, pressure, chemicals, height, loud noise, launched or spinning parts. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
- CAND-086: "Physics kit family: Electrostatics" (a commercial kit title only; nothing was read beyond it; no source page, no URL recorded). **Redesign from concept: no geometry, text or images copied.** The leaf electroscope is a public 18th-century instrument.
- The model is an own calculation with no outside numbers.

## 11. Not yet known
Nothing has been made and nobody has rubbed a bottle for this card. A bench run must confirm the opening, the height at the first movement, how paper clips bend and lie in the groove, and the size of the tick (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **A rubbed bottle instead of a rubbed straw.** One straw carries too little charge: 14 % of simulated homes. It also ends the search for plastic straws.
- **The pot is a cut bottle**; the printed housing with its window and the scale holder are out. Only the lid is printed.
- **The leaves** are 5 × 70 mm and hang loosely by a hole, not 8 × 40 mm. The foil is a 7 cm square laid straight on the lid, not a 40 mm disc on card.
- **The hook** needs one bend by hand and no pliers; it lies in a groove, not in a narrow bore, so there are no fit variants.
- **One question** (not rubbed or rubbed) instead of three materials, two ways and a score. The breath test, the thick-leaf failure and the magnet check are out. Touching is now the 9–12 question.
- **New safety lines:** implants, flames and fumes, electronics, taped edges, bottle caps, wire ends, pencil point, wet floor.
- Story sections are out. Grams and hours are the slicer's: 40 g, 1.8 h → 25.6 g, 0.8 h.
