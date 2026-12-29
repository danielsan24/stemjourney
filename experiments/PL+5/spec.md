---
exp_id: PL+5
code: PL+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "Count the Wind"
tier: optional
week: null
arc: 6
branches_from: PL-1
row: R09
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 30, 9-12: 45}
print_hours: 3.0
filament_grams: 55.7
source_candidates: [CAND-359]
licence_provenance: redesign-from-concept
status: prepared
---

# PL+5: Count the Wind (activity card)

## 1. What the card does
A rotor with four pointed cups hangs on a handle that the child holds in one hand. The child guesses which way it will go round, finds out in the wind, and then counts its turns for 10 seconds behind a wall and in the open.

- **Question:** The wind blows on all four cups. Which way will they go round?
- **Idea:** wind pushes harder on the open side of a cup than on its pointed back. So the pointed backs always go first, and more wind gives more turns.
- **One thing to change:** the place, and with it the wind.
- **The surprise:** many children say the open sides go first and scoop up the air, or that the way round depends on where the wind comes from. It never changes.
- **9–12, go further:** in the open, count with the handle held as high as you can reach, then at knee height. Three counts each, take the middle one. Grass, bushes and the ground slow the wind down, so there are more turns high up.
- **Bands:** 6–8 one count in each place; 9–12 three counts and the middle one, and the go-further.

## 2. Steps
1. Fold the paper strip over the roof edge of one cup and tape it down. This is the marked cup.
2. Hold the handle upright, under the wide disc. The other hand hangs the rotor on the tip.
3. Guess first: open side first, pointed side first, or does it change?
4. Go outside, into the open. Hold the handle out to the side, upright. Look: which side goes first?
5. Turn right round, so that the wind comes from your other side. Hold the handle out again. Does the rotor go the other way now?
6. Stand close behind the wall. Wait while the grown-up counts slowly to 20. Count the marked cup for 10 seconds. Write the number.
7. Stand in the open. Wait, count and write again.

**Who holds what:** one hand on the grip, one hand hangs the rotor on. While it spins, only the hand on the grip. The grown-up times and stays beside the child. It comes apart by lifting the rotor straight up.

**No wind that day:** walk quickly on a clear, flat path; the child looks ahead and the grown-up walks beside and watches the rotor. Then both stop and look which side goes first while the rotor slows down. **No good place outdoors:** the same walk indoors, in a long, clear corridor or hall with a flat floor, away from stairs. This shows the way round, and turns, but no two places. Model: on 8.5 m of walking the rotor makes half a turn or more in 91 % of simulated homes.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
| | 9 of 10 simulated homes |
|---|---|
| turns in 10 s in the open | about 2 to 15, often about 8 |
| turns in 10 s close behind a wall | 0 to 3 |
| turns in 10 s on a quick walk without wind | 2 to 9 |
| spin check indoors: turns on by itself after a gentle push | 7 s to 26 s; the check asks for 5 s |
| 9–12, reach height against knee height | about 10 against about 1; knee height is often 0 |
| wind that starts the rotor | about 1.0 m/s |
| push on the open side against the pointed back | roughly twice (1.5 to 3.3 times, assumed) |

**2000 simulated homes for each arrangement** (wind, ground, height, shelter, puffs, push on the cups, rub of the tip, weight, a leaning hand, all varied at once):

| arrangement | way round is seen in the open | open beats wall by 3 turns or more | turns on a quick walk |
|---|---|---|---|
| **this card** | **97 %** | **95 %** | **93 %** |
| no pencil lead on the tip | 92 % | 90 % | 84 % |
| thinner cup walls, 0.87 mm straight through (an earlier version) | 97 % | 96 % | 97 % |
| the prepared design: four clipped cups, cone tip in a narrow hole | 92 % | 88 % | 81 % |
| this card on a day with only a light breeze | 46 % | 41 % | 91 % |

So the day matters most: **leaves and small twigs must keep moving.** The rotor needs time to speed up, so the child waits 20 seconds before each count. The day before, the grown-up rubs pencil lead on the tip and does the spin check. The effect is modelled, not bench-tested; every assumption is listed in `expected.md` as assumed.

The rotor's cups move much slower than the wind and the ratio is not known without a bench run, so the card gives turns, never a wind speed.

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): does not turn, rubs on the handle, too fast to count, every count different, both places the same, marked cup lost, rotor falls or is lifted off.

## 5. Time
Print 3.0 h (slicer estimate). Grown-up: 5 minutes for clearing and the spin check, 5 minutes the day before for the strip and a look at the place. Session 6–8, 30 min: mark and hang 5, guess 3, which way 7, two counts 10, clean-up 5. 9–12, 45 min: 15 more for three counts in each place and the go-further. Estimates; the way to the place is extra.

## 6. Reuse
No Core part is reused. The card needs nothing from station PL-1 (checked against `experiments/PL-1/cad/pl_1.py`: its base, arch, bob and lid have no use here).

## 7. Printing
One plate (220 mm bed), two plates (180 mm bed). OrcaSlicer, Bambu Lab A1, stock profile: **55.7 g, 3.0 h**; the plates load and slice cleanly for the A1, P2S and A1 mini (printers and profiles: `print/compatibility.md`). A1 mini: native fit. Ordinary PLA, 0.20 mm layers, no supports, no brim, nothing to change in the slicer.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| rotor | 1 | 162.4 × 162.4 × 56.4 | four pointed cups on a cross, with a hub; turns in the wind |
| handle | 1 | 50 × 50 × 161 | grip, wide disc that keeps the hand away, blunt tip for the rotor |

**Needed:** paper (a strip of 2 cm by 6 cm, and a sheet to write on); sticky tape; a pencil; a clock or timer that shows seconds (the phone). **Nice to have:** a dark marker for the strip. **Needed outdoors:** a wall or thick hedge with an open spot near it. **Top-up:** none.

## 9. Safety
| hazard | rule |
|---|---|
| a spinning rotor | designed out first: 37 g, at 3 turns a second about 16 mJ, a light tap; corners cut flat, backs blunt; it lifts off instead of pinching; the disc guards the hand. Then: faces, hair and fingers away, held out to the side, never towards anyone |
| the handle's tip | a round nib, 1 mm radius, on a neck 8 mm across with a sloping shoulder; inside the hub in use. No skewer, no needle. Never run with it |
| outdoors | no traffic, water, steep drops, balcony, roof; both feet on the ground, never climb; inside when big branches move or with lightning or thunder; never look towards the sun |
| walking without wind | clear, flat path, or indoors a long, clear corridor or hall with a flat floor, away from stairs; never run; the child looks ahead, the grown-up walks beside and watches the rotor |
| cutting | the grown-up cuts the paper strip |
| small things | both parts about 50 mm or more on every side; nothing small is hung on the rotor |
| broken bits | the cup walls are 1.2 mm straight through at the thinnest: check before every session, bin them; stop if a cup, the cross, the hub or the handle cracks or chips |
| under 3 | rotor, handle, paper strip and broken bits out of reach, during and after the session |

No water, magnets, heat, chemicals, pressure, sharp tools, batteries, light or noise. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-359: "Catch the Wind", https://www.howtosmile.org/resource/catch-wind, and https://www.meteored.com.ar/noticias/ciencia/dia-del-nino-ideas-juegos-juguetes-caseros-aprender-ciencia-jugando-reciclado-domingo-regalo-ninez.html; both all rights reserved, cited by URL only. **Redesign from concept: no geometry, text or images copied.** The cup anemometer is a public 19th-century instrument.

## 11. Not yet known
Nobody has made this design yet. A bench run must confirm how freely the nib turns, the counts, and that the cups survive a fall (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **Two printed parts, not seven.** The rotor is one piece and the child holds it in the hand. Out: four clipped cups, their fits, the glued tip, the skewer, the base and the ballast bottle. Nothing can fly off, nothing is cut to a point or glued.
- **Pointed cups, not half spheres.** The triage asked for 45-degree cones. A cone that lies on its side still closes with a flat roof, so each cup is a four-sided pyramid standing on its edge: all sides print at 45 degrees or steeper in one piece.
- **A question with a sure answer.** "Which place has the most wind?" depends on the day. "Which way will they go round?" is answered every time the rotor turns. The count comes second and measures the same idea.
- **The planned mistake is out:** no cup can be put on backwards any more.
- **No wind speed in m/s** and no walk at a measured speed: the ratio is not known without a bench run. In its place, 9–12 compares two heights.
- **The day rule:** leaves and small twigs must keep moving, and 20 seconds of waiting before each count.
- **Out:** story sections. Grams and hours are now the slicer's: 55 g, 1.8 h → 55.7 g, 3.0 h.
