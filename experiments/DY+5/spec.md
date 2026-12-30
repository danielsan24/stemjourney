---
exp_id: DY+5
code: DY+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Ice Cube Race"
tier: optional
week: null
arc: 4
branches_from: DY-1
row: R06
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 45, 9-12: 50}
print_hours: 1.82
filament_grams: 57.9
source_candidates: [CAND-076]
licence_provenance: redesign-from-concept
status: prepared
---

# DY+5: The Ice Cube Race (activity card)

## 1. What the card does
Water is frozen in two equal yoghurt pots: two big round ice cubes. One pot stands bare on a tray. The other gets a printed coat: a wide cover that stands over the pot and touches it nowhere. After 30 minutes the child pours off the water from each pot and reads it on a syringe.

- **Question:** Ice puts on a coat. Will it melt faster or slower?
- **Idea:** ice melts because warmth from the room gets into it. The coat keeps a layer of still air round the pot, and warmth crosses still air slowly.
- **One thing to change:** coat or no coat. Same pots, same water, same freezer, same tray, same time.
- **The surprise:** many children say faster, because coats are warm. A coat makes no warmth. It slows warmth down: out of you, or into the ice.
- **9–12, go further:** what share of the 60 ml melted in each pot? Another day, race the printed coat against a dry towel wrapped round and over the second pot.

## 2. Steps (pages 4 and 5)
The evening before, on the Grown-up check: three full 20 ml syringes of tap water into each pot, both pots level in the freezer overnight.
1. The grown-up takes both pots out of the freezer by the rim, with dry hands, and stands them on the tray, a hand's width apart.
2. Put the coat over one pot. The hem lies flat on the tray.
3. Guess first: faster, slower or the same?
4. Set the clock to 30 minutes. Do not lift the coat. Do something else; the grown-up stays with the pots.
5. Time's up. The coat stays on while the bare pot is measured. Bare pot: wipe the outside dry. Tip the water slowly into the jug. If the ice slides out, lift it out.
6. Tilt the jug and pull the water up with the syringe. Read the ml and write it down. Empty the jug.
7. Lift the coat straight up with both hands and put it down next to its pot.
8. The pot from under the coat: the same again.

The ice stays in the pots until the two numbers are compared. Then the grown-up tips the ice into the sink and wipes up.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
| | bare pot | pot under the coat |
|---|---|---|
| water after 30 minutes, middle of the simulated homes | about 10 ml | about 2 ml |
| 5 % to 95 % of the homes | 5 to 18 ml | 0 to 5 ml |
| after 45 minutes (help row) | about 18 ml | about 6 ml |

**Proof over 4000 simulated homes.** Room 17 to 29 °C and damp or dry, freezer −22 to −12 °C, pots 44 to 72 mm wide at the base, plastic to metal under them, draughts, uneven filling, water left behind, and a reading error of 0.8 ml on each pot, all drawn at once. "Seen" means at least 3 ml more and at least 1.4 times as much water from the bare pot.

| arrangement | seen |
|---|---|
| prepared spec, one ice cube in a yoghurt pot and one in a 40 mm double-wall box, 30 min | 6 % |
| **this card, 30 min** | **98 %** |
| this card with 40 ml of water | 93 % |
| this card, 20 min only | 74 % |
| this card, 45 min | over 99 % |

In 99.9 % of the homes the bare pot gives at least 1 ml more. The nominal difference is 5.6 times a child's reading error on a difference: "clear". Every range is assumed, not measured. **The grown-up tries nothing with ice the day before**; the one check is that the coat stands over the pots. A dry towel does about as well as the coat in the model, usually a little better: the card asks and does not promise a winner.

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): hardly any water in either pot, nearly the same water, the coat does not stand flat, a pot leaks, the ice slides out, more water than the syringe holds.

## 5. Time
Print 1.82 h (slicer estimate). The evening before: 10 minutes. Session: 5 minutes of set-up and guess, 30 of waiting, 8 of measuring, 2 of clean-up: 45 min (6–8); 5 more for the sums (9–12). About 15 of these minutes are busy.

## 6. Reuse
No Core part is reused. The card needs nothing from station DY-1. No interface was taken from other CAD, so nothing had to be compared.

## 7. Printing
One plate on both bed sizes. OrcaSlicer, Bambu Lab A1 profile, stock settings: **57.9 g, 1.82 h**; all plates load and slice cleanly for the A1, P2S and A1 mini profiles. A1 mini: native fit. Ordinary PLA, 0.20 mm layers, no supports, no brim, nothing to change.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| coat | 1 | Ø 110.5 at the hem, 83.8 high; inside Ø 102 × 82; two 4 mm air holes | keeps still air round one pot |

**Needed:** two equal small plastic yoghurt pots, empty and washed, at most 95 mm across the rim and 78 mm tall; tap water, 60 ml for each pot; a needle-free 20 ml syringe; a measuring jug; a tray; a towel; a clock or timer; a pencil and paper; room in the freezer overnight. **Nice to have:** a second dry towel (9–12, another day). **Top-up:** none.

## 9. Safety
| hazard | rule |
|---|---|
| ice straight from the freezer | it can stick to wet skin or a tongue: the grown-up takes the pots out with dry hands, by the rim; nobody licks the ice; the child touches it only after the 30 minutes, when it is wet |
| eating | nobody eats the ice or drinks the water |
| ice and small children | a piece of ice can choke: out of reach of children under 3, into the sink straight after the session |
| water | at most 120 ml, on a tray; wipe spills at once, a wet floor is slippery |
| syringe | never had a needle; its small cap goes in the bin before the session; never in the mouth, never pointed at anyone |
| pots | plastic only, never glass: glass can crack in the freezer; a cracked pot is not used |
| coat over a face | designed out: two air holes go right through its closed end, so it can never seal; it is still not for faces |
| small parts, broken bits | the coat is 110 mm wide, one piece; check before every session, bin broken bits |

No magnets, batteries, heat, pressure, chemicals or sharp tools. No warm water, lamp or hair-dryer to speed it up. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-076: a kit-family title from the seed catalogue ("Heat Transfer"). `research/candidates.jsonl` records no URL for it (`"urls": []`) and the licence as "title only, no source page". It is a commercial kit, not an allowed licence; nothing was read beyond the title. **Redesign from concept: no geometry, text or images copied.**

## 11. Not yet known
Nothing has been made or bench-run. A bench run must confirm the two amounts of water, that common yoghurt pots fit under the coat, and that they do not crack with 60 ml of ice (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **The ice is frozen in the pots.** One loose cube gives 1 to 2 ml in 30 minutes and hides behind the drops left in the box: the pot and the double-wall box could be told apart in 6 % of simulated homes. Ice that touches its pot takes up the room's warmth faster, and both pots hold the same ice.
- **The double-wall box became a coat over one of the pots.** Pot, still air, coat: that is the double wall. Now only the wall differs. In the prepared spec pot and box also differed in size and shape. No printed part has to hold water.
- **The open cube is gone** (the triage line kept it). The bare pot is the comparison; a third contestant would change a second thing.
- **Dense and air-pocket boxes are gone**, as the triage says. One printed part instead of six: 71 g → 57.9 g.
- **The blanket idea is the question itself** and no longer a side test.
- **No teaspoon, scale, cling film or rubber band.** No matching of ice cubes.
- **Waiting 30 minutes**, not 40: 45 minutes is the cap for ages 6 to 8.
- **Out:** story sections. Difficulty 2 → 1: no fits, no assembly.
