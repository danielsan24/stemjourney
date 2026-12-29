---
exp_id: OP+1
code: OP+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Turn-Dark Window"
tier: optional
week: null
arc: 3
branches_from: OP-1
row: R03
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 20, 9-12: 35}
print_hours: 1.3
filament_grams: 36
source_candidates: [CAND-012]
licence_provenance: redesign-from-concept
status: prepared
---

# OP+1 — The Turn-Dark Window

An activity card (`design/CARD_TEMPLATE.md`), English only. The words to print are in `contract.json`. It takes in the best of OP+2 (tape layers on a clear lid) as "9–12: go further".

## 1. Concept
Polarising film lets through only light that wobbles one way. Turn one piece of film over another and the light gets dimmer; a quarter turn stops nearly all of it.

- **Question:** How far must you turn the dial to make the window darkest?
- **One thing changes:** how far the dial is turned.
- **Answer:** a quarter turn, from 12 to 3. Dark again at 9, bright at 12 and at 6.
- The title already says that the window turns dark, so the question asks how far.

## 2. How it works, and the numbers
The **base** lies on a white phone or tablet screen and holds film piece 1. The **dial** turns in the base and holds film piece 2. The child looks straight down and reads the pointer on the base's numbers, 1 to 12 like a clock.

Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**; every assumption (film, cutting, screen, room light, a child's eye and hand) is varied at once over 4000 simulated homes. "Works" means at least 4 times less light, a clear drop in brightness, and darkest nearest to 3.

| arrangement | works | clearly dark somewhere |
|---|---|---|
| **this card:** two films, the whole window first turned to its brightest place on the screen | 97.1 % | 100 % |
| the same beside a sunny window | 81.2 % | 86.7 % |
| two films, window put down once, any way round | 84.2 % | 87.5 % |
| two films, white paper on the screen | 92 % | 97.5 % |
| one film on the bare screen (the prepared spec's first test) | 11.9 % | 49 % |

- **Why turn the whole window first:** the light of many screens already wobbles one way. If film 1 lies across it, the window stays dim whatever the dial does.
- **How dark:** 64 times less light than at 12 in the middle home, 22 times at the 5th percentile. Room light on the film keeps it from being black.
- **The guess is clear:** in 9 of 10 homes the child's darkest place lies between 2.6 and 3.4. The wrong guesses, 1 and 6, are 8.9 and 13.3 times the noise away.
- **In between:** 75 % of the brightest light at 1, 25 % at 2 (perfect films).
- **Tape layers, 9–12:** two of the layer counts 1, 2 and 3 look clearly different in 87 % of simulated homes, with a clear colour in 81 %. How strongly a tape acts is assumed. The card says "most shiny clear tapes".

**The grown-up tries once, the day before:** bright at 12, darkest close to 3. This finds film that was cut or laid the wrong way.

## 3. Ages
- **6–8:** guess, turn, find the darkest numbers. The grown-up reads aloud.
- **9–12:** the same, alone; then tape layers on a clear lid.

## 4. Reuse: none
No part of OP-1 or OP+2 is used, so there was no Core CAD to compare with. Every family prints the same two files.

## 5. Steps
Before the session the grown-up has fitted and checked the film, made the screen white, found the brightest place of the whole window with the pointer at 12, and turned the phone so that 12 is far from the child.

1. Look straight down through the window, about a ruler's length (30 cm) above it. The pointer is at 12.
2. **Guess:** how far must you turn the pointer to make the window darkest: to 1, to 3 or to 6?
3. One hand holds the base flat on the screen. The other turns the dial slowly from 12 towards 1 and on. Go a little past the darkest place and come back. Which number is nearest?
4. Turn on, all the way back to 12. Write down every number where the window is darkest, and every number where it is brightest.

**9–12: go further**
5. The grown-up cuts shiny clear tape into 6 strips about 8 cm long and puts the scissors away. Stick 1, 2 and 3 layers side by side on a flat, clear plastic lid.
6. Leave the base on the screen, lift the dial out, lay the lid on the base and set the dial on the lid, pointer at the darkest number. Turn the lid slowly. Which colours do you see for 1, 2 and 3 layers?

**It comes apart again:** the dial lifts straight out. Film comes out by peeling off two bits of tape.
**Hands:** one on the base, one on the dial; left or right. If that is hard, the grown-up holds the base.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| dim all the way round | the screen's light wobbles across film 1, or the screen is dim | pointer to 12, turn base and dial together to the brightest place; full brightness |
| dark at 12, bright at 3 | one film piece lies the other way | turn one piece over like a page; else cut one new piece with its long side across the sheet |
| never really dark | bright room, or cover sheets still on | dim the room; peel both faces |
| no change at all | a piece is missing or not linear polarising film | check both pockets and the label |
| darkest between two numbers | film cut or laid askew | nearest number, or straighten the film |
| the base turns or tips | not held, or pressed on its edge | hold it flat; the grown-up holds it |
| the dial is stiff | tape or strings stick up | press flat, peel off |
| the screen goes off | screen timer | set it to stay on |
| tape shows no colours | lid at the wrong angle, or matt tape | turn the lid a little more; another shiny clear tape |

## 7. Time
- **Printing:** about 1.3 h, about 36 g (slicer estimate: 36.2 g, 1.26 h; `release/slicer.json`; sliced, not printed). One plate on a 220 mm bed, two on a 180 mm bed.
- **Grown-up before:** about 20 min, most of it the day before. **Session:** about 20 min (6–8), 35 min (9–12). **Clearing up:** 2 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| base ×1 | 106 across, 6.2 high | numbers 1 to 12, well for the dial, pocket for film piece 1 |
| dial ×1 | 70 across, 75.5 with its pointer, 12 high | pointer, grip ring, pocket for film piece 2 |

**Needed, from home:** a phone or tablet with a screen at least 6 cm wide; clear sticky tape (4 bits, about 1 × 2.5 cm; 9–12: 6 strips, about 8 cm long); a ruler; a pencil; a dark pen; scissors (grown-up only).
**Bought:** one sheet of linear polarising film, at least 10 × 10 cm, at most 0.8 mm thick, not sticky-backed, about €4 (`topups.csv`; the price is an estimate).
**Nice to have, 9–12:** a flat, clear plastic lid, at least 8 cm wide.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Eyes and the sun:** never look at the sun, with the film or without it. Designed out as far as possible: the window lies on a screen on the table and is looked at from above, so nobody holds it up. The rule stands at the first look and again at the 9–12 extra.
- **Light:** the screen only. No torch, no lasers.
- **Scissors:** grown-up only, before the session. The film is two oblongs with straight cuts; the round discs of the prepared spec are gone.
- **Small parts:** base and dial are 70 mm or more across. The film pieces (45 × 35 mm) are taped into pockets. Offcuts, cover sheets, tape and broken bits go in the bin, out of reach of children under 3.
- **Dim room:** light enough to walk about safely.
- **Pointer:** a solid wedge, 14 mm wide where it joins the dial. No snap tabs and no pinch point: the dial lies loose in a shallow well.
- No water, magnets, batteries of our own, heat, pressure, glass or launched parts.

## 10. Science
- Two ideal films turned by an angle pass cos² of that angle of the light that gets through when they are lined up (Malus's law): 75 % at 30°, 50 % at 45°, 25 % at 60°, none at 90°.
- "Like a wave on a skipping rope" is a picture, not the mechanism. The card does not say that the film has slots.
- The light of many screens, not of every screen, wobbles mostly one way.
- Two films lined up are still dimmer than no film: the first one stops about half of ordinary light. "Bright" on the card means the brightest the window gets.
- Tape: the plastic delays one part of the wobble against the other; how that changes the light depends on the colour. Shown only between two films.
- NGSS: 4-PS4 (waves as a model), carrying out investigations. Indicazioni Nazionali: la luce, osservare e verificare ipotesi.

## 11. Licence provenance
CAND-012 ("Polarization 101") has no URL: `research/candidates.jsonl` holds a title only, with no source page, and gives its licence as "title only, no source page". The licence is therefore not verified, so nothing is taken from it. Redesign from concept: no geometry, text, picture or number copied. Crossed polarisers and coloured tape between them are classical demonstrations. No outside source was used for the CAD or the model; the material values are assumed.

## 12. Needs a human
No part has been printed. Not tried by anyone: how dark a cheap film gets, finding the brightest place of the whole window on a phone, the dial over taped film, colours of real tape. The film check the day before is the check in each home. The film's price and an example seller need confirming.

## 13. Changes from the prepared spec
- **Two films from the start.** One film on a bare phone works in 12 % of simulated homes. Its planned failure ("it's broken") depended on the family's phone.
- **The question** is how far to turn, not what happens: the title gives that away.
- **Clock numbers** instead of a 0 to 180 scale: a 6-year-old can read them.
- **Oblong film pieces in oblong pockets** instead of Ø 41 mm discs: straight cuts, no template, no direction marks, and they cannot turn in the pocket.
- **Dropped parts:** the disc template, the snap retainer and the separate window frame. Three parts and a snap became two parts and none.
- **Dropped steps:** the glare hunt (a tray of water, and reflections of the sun), the 15 degree brightness table, the story sections.
- **From OP+2:** clear lid and tape layers as the 9–12 extra. The stretch clamp and the cut bottle strips stay out.
- **Print:** 32 g and 1.6 h planned, now 36 g and 1.3 h (slicer).
