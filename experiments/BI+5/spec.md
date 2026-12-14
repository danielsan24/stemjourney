---
exp_id: BI+5
code: BI+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Window Bee Hotel"
tier: optional
week: null
arc: 5
branches_from: BI-1
row: R08
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 2.1
filament_grams: 66
mass_model: corrected
source_candidates: [CAND-303]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# BI+5 — The Window Bee Hotel

## 1. Concept
Solitary bees lay eggs in narrow tunnels, walling each egg into its own cell with a pollen store, and over weeks the egg becomes a larva and then a cocoon, which we can watch through a window without disturbing them.
- **6–8:** a mother bee fills a tunnel with little rooms, each with food and one egg; through the window we see the rooms fill up and the babies grow.
- **9–12:** solitary bees (such as mason bees) don't live in hives; each female builds her own nest. She packs pollen and nectar into a cell, lays one egg on it, and seals it with a mud wall, then builds the next cell. Larvae eat the store, spin cocoons and stay there until next spring. Different bee species choose different tunnel widths, so offering 6, 8 and 9 mm grooves lets us count which width is chosen.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | helps assemble the trays, decorates the sleeve label, checks the window once a week with the adult (lifting the shade flap for one minute), draws what they see | same; plus keeps a weekly log of sealed tunnels per groove width, sketches cell walls and counts cells, compares with their prediction |
| reading | read-aloud by the adult | reads alone |
| steps the child does | build session + weekly 5-minute looks | build session + weekly looks + tally by width and a cell-count sketch |
| prediction form | pick a picture: thin, middle or wide tunnel gets filled first | sentence + reason: "The __ mm grooves will be chosen most because…" |
| why-it-works | contrast picture: empty tunnel vs tunnel with rooms (food + egg + mud wall) + ≤ 2 sentences | Claim–Evidence–Reasoning with their tally and sketches |

## 3. Pedagogical devices used
- **POE:** predict the chosen width → observe over weeks → explain (introduced MS-1).
- **5E:** episode spine (Explore runs over weeks).
- **CER (9–12):** from the tally and sketches.
- **Productive failure:** the first hotel is hung in full afternoon sun on the courtyard wall "where everyone can see it"; after two weeks nothing has moved in, and the window fogs. Moving it to a morning-sun spot, sheltered from rain, at about 1.5 m, is the fix (introduced MS-1). Not every hotel is used in a season, and that is also a result.
- **Dialogic prompts:** "What does a bee need to find near her nest?", "Why might different bees choose different tunnels?"
- **Guided-discovery fading:** build pictured; siting is decided by the children with a checklist.

## 4. Builds on
- **Earlier episodes:** BI-1 (looking closely with a magnifier); BI-2 (Window on a Seed: watching something develop through a window over days) if done.
- **Prerequisites for an optional entry:** BI-1 done. Skills: careful looking; weekly recording.

## 5. Episode premise
Teo sees a small fuzzy bee disappear into a crack in the courtyard wall and come out without its yellow load. What is inside? The children print a bee hotel with see-through tunnels and a shade flap, and spend a season watching. Side-quest off A Drop that Magnifies. Full premise: `content/BI+5/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** in spring and early summer, in many towns, mason bees or leafcutter bees find a well-sited hotel within weeks; through the window you see pollen loaves, eggs, larvae growing over 2–4 weeks, then cocoons; tunnel ends are capped with mud (mason bees) or leaf pieces (leafcutters). Some hotels are not used in their first season. The family's own tally is the result.
- **Designed expected failure (productive failure):** badly sited hotel (hot sun, rain) → no visitors, fogged window.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| no bees after 3–4 weeks | wrong place, wrong time, or no flowers nearby | move to morning sun, sheltered, 1–2 m high, facing south-east; plant or keep flowers nearby; try again next spring |
| window fogs or drips | sun heating the sleeve; rain getting in | site in morning sun only; the bottle sleeve overhangs 3 cm as a roof |
| trays can't be seen | shade flap stuck | the flap clips on and off; lift it for one minute only |
| shade flap soggy or torn | card got damp inside the sleeve | the adult makes a new foil-wrapped card strip (home kit); wrap the foil all round so no card edge shows |
| ants or spiders in the tunnels | too low or touching plants | hang it off the wall on the saddle; adult checks |
| mould in a tunnel | damp | the adult removes that tray in winter, cleans it, and throws the contents away unopened |

## 7. Time
- **Printing:** ≈ 2.1 h, 66 g of PETG on the corrected mass model (Q-009). The pre-Q-009 plan (76 g, 3.8 h) re-estimates to about 95 g, 4.6 h, over both caps. On the corrected model each solid 150 × 30 × 12 tray alone was ≈ 25 g. The re-plan keeps the three trays, the six 150 mm tunnels, the 6 / 8 / 9 mm widths, the bottle-strip window and the rain sleeve. Each tray becomes a channel profile: the half-round grooves are 1.6 mm troughs, open underneath, with 1.2 mm side walls, 8 mm tall instead of a 12 mm solid block. The shade flap becomes a strip of card wrapped in aluminium foil (home kit), held by the frame's clip wedges. The wall bracket becomes a light wall saddle lashed to the sleeve with string. Per part (corrected model: shell = min(volume, area × 0.85 mm), 20 % infill, PETG 1.27 g/cm³, 8 mm³/s):
  - nesting trays (×3): 150 × 30 × 8 channel, two half-round troughs (6, 8 or 9 mm) with 1.6 mm walls, 1.2 mm side walls, 1.6 mm closed end; volume 11.8 / 12.3 / 12.6 cm³, area 216 / 235 / 244 cm² (all shell) → 15.0 + 15.7 + 16.0 = 46.7 g, 1.3 h
  - window cover frame (×1): 150 × 40 outline of 4 × 5 mm rails with four clip wedges → 9.3 g, 0.26 h
  - wall saddle (×1): 70 × 40 × 2 wall plate with two windows and a nail keyhole, two curved cradle arms for bottles Ø 85–95, a 5° spacer rail, string slots → 9.9 g, 0.27 h
  - plate overhead (2 plates) 0.3 h. Total 65.8 g, 2.10 h. Walls ≥ 1.6 mm on the troughs (tunnel walls, outdoor) and saddle arms; ≥ 1.2 mm elsewhere.
  - Removed: printed shade flap 150 × 40 × 2 (≈ 14 g); the solid tray blocks (≈ 25 g each); the 80 × 60 × 40 ring bracket (≈ 18 g).
- **Season:** outdoor-warm. Build and hang in early spring (a buffer week); observe through spring and summer; the adult takes the trays in for cleaning in late autumn after the cocoons hatch the next spring, or keeps them in a cool shed.
- **Family session:** 6–8: 40 min build; 9–12: 50 min build; then a 5-minute weekly look.
- **Adult prep:** 15 min: cut the top and bottom off a 1.5 L plastic bottle as the rain sleeve; cut a 150 × 40 mm card strip and wrap it in aluminium foil (the shade flap); choose a site.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` (run with `--density 1.27` for PETG) must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| nesting trays (×3) | 150 mm-long channel trays (re-plan, corrected model), each with two half-round grooves (6, 8 or 9 mm) along the top face as 1.6 mm troughs, open underneath; the window strip lies over the grooves to make closed tunnels; one end closed, the other open | 150 × 30 × 8 | PETG (reason: outdoor sun and damp; PLA softens near 55 °C and creeps in a hot sleeve) — PLA acceptable in full shade | — |
| window cover frame | clips the trays together under a clear strip cut from a plastic bottle, so each tunnel has a see-through top; the same clip wedges hold the foil-card shade flap | 150 × 40 × 5 | PETG | clip wedges take strips 0.2–0.5 mm and the card flap (adjustable) |
| wall saddle | hangs on a nail through its keyhole and cradles the bottle sleeve (tray stack inside), lashed on with string through two slots, tilted 5° downward so rain runs out; a second string to the nail stops it swinging | 70 × 40 × 30 | PETG | cradle arms take bottles Ø 85–95; string lashing is the adjustable feature |

All parts print flat without supports; grooves are half-round channels open on top (each tray prints top face down: the troughs build up as convex half-tubes, and the groove tops close as short arches of ≤ 9 mm span, within the 20 mm bridge rule). Tunnel walls ≥ 1.6 mm, other walls ≥ 1.2 mm.

Episode total: **≈ 66 g, ≈ 2.1 h** (PETG, corrected-model plan, not yet confirmed by CAD). Groove widths come from published bee-hotel guidance (6–9 mm for common solitary bees).

**Home kit:** 1 smooth 1.5 L plastic bottle (rain sleeve, and a clear strip cut from its side for the window); card 150 × 40 mm wrapped in aluminium foil (the shade flap); tape; string (lashing the sleeve to the saddle) and a nail already in the wall for hanging (the adult); pencil and paper for the weekly log; markers.

**Top-up:** none (the source's wooden box, slate roof and acrylic trays are replaced by printed trays, a bottle sleeve, a bottle-strip window and a foil-card flap).

## 9. Safety notes (feeds the Grown-up check)
- **Bees:** solitary bees are gentle and very rarely sting; still, nobody pokes the hotel, blocks a tunnel or stands in the bees' flight path; watch from the side. Anyone with a bee or wasp sting allergy keeps a distance and the adult does the window checks. If wasps nest in it, the adult removes it.
- **Microbes and mould (F7):** the tunnels are never opened by children. If a tunnel goes mouldy, the adult removes that tray in winter and throws the contents away unopened; nothing is cultured.
- **Height and tools (F14):** the adult hangs the hotel (ladder use, if any, is adult only) and cuts the bottle.
- **Small parts (rule 21, F13):** all printed parts ≥ 40 mm. Younger children in the house: the hotel is mounted out of reach.
- **Outdoors:** stay in the courtyard or garden; hands washed after weekly looks.
- **Magnets, heat, chemicals, water, pressure, batteries, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; PETG prints hotter than PLA, still adult-only; children away from the running printer.
- **What the adult does:** cuts the bottle; wraps the card flap in foil; lashes the sleeve to the saddle and hangs the hotel; lifts the flap for checks with small children; handles any cleaning; asks "what does a bee need nearby?"
- **What the child does:** assembles trays, chooses the site with the checklist, predicts, observes weekly, records.
- **Clean-up:** at the end of the cycle, the adult cleans trays with water and dries them.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — life cycles of animals, pollinators and plants, respect for the environment; observation over long times.
- **NGSS (K–6 practices):** planning and carrying out investigations; analysing data; obtaining information. Content pointer: 3-LS1-1 (life cycles), 2-LS2-2 (animals and pollination).

## 11. Licence provenance
- Source candidate CAND-303: NHBS "Observation bee hotel" (https://nhbs.com/observation-bee-hotel), retailer listing, licence not stated; NC State Extension "How to manage a successful bee hotel" (https://content.ces.ncsu.edu/how-to-manage-a-successful-bee-hotel/bee-hotel-design-and-placement), licence not stated (read for placement and tunnel-width guidance only).
- **Redesign from concept: no geometry, text or images copied.** The split grooved trays, window frame, foil-card shade flap and wall saddle are original designs.
