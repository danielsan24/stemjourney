---
exp_id: LO-1
code: LO-1
title: "The Secret Wheel"
tier: core
week: 42
arc: 6
row: R12
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 30, 9-12: 45}
print_hours: 1.6
filament_grams: 52
source_candidates: [CAND-392]
licence_provenance: redesign-from-concept
status: stage2a
---

# LO-1 — The Secret Wheel

Stage 1, run 9 (s1-r9-LO-1, 2026-12-13). Redone from the prepared spec. Grams and hours are model estimates; CAD as built in stage 2A (s2a-r9-LO-1, `cad/lo_1.py`); nothing is bench-tested. The booklet never says "tested" or "built".

Pages: 14 (page ladder: adult 334.8 mm, instructions 680.0 mm)

## 1. Concept
A shift code moves every letter the same number of places round the alphabet (after Z comes A); turning the same number of clicks the other way moves every letter back.
- **One variable:** the way the child turns the inner disc for the same 3 clicks when reading a code: star way (the way it was coded) or ring way.
- **6–8:** code your name with a key you choose; read Pia's SLD both ways; read the rooftop note.
- **9–12:** the same, plus: crack a note with no key by trying clicks one at a time (only 25 keys exist, so a shift code is a game, not a safe); a written claim, evidence, reasoning.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| reading | the grown-up reads aloud | reads alone |
| child's choice (changes the outcome) | the key (1 to 25 clicks) for their name, and the key and message of the reply | the same |
| prediction | hold up a card: star way, ring way, either way | the card and a written reason |
| extra | — | crack GWNSL F UJSHNQ by trying keys; Logbook with CER |
| show someone | send a coded name and show how to read it | the same, or let them guess the way first |

## 3. Pedagogical devices used
POE (guess the way, try both, explain); 5E spine; productive failure (star way again gives VOG; designed, deterministic, met by every reader who tries the star way, step 11 comes before step 13); dialogic prompts ("What do you notice when you go past Z?", "How many clicks make a full turn?"); CER for 9–12; counting clicks like gear teeth (MC-1).
**Difficulty:** stays 1. The prepared spec had letter-frequency tallying in the main session; it moved to page 14 Try this too, so no new method enters the session. Systematic trial of keys (9–12) is counting, already met in MC-1.

## 4. Builds on
MC-1: turning wheels, counting teeth, a full turn brings a wheel back to the start (the recall sentence, page 5).

## 5. Episode premise
See `content/LO-1/premise.md` (rewritten this stage). Changes from the prepared premise: the note now carries a message the story needs (TEA AT FOUR, a time and place); Pia's coded name corrected (key 3 gives SLD, not EHD); the moulded "code →/← uncode" arrows removed because they stated the answer; the three guesses are now about the one variable, with surface reasons (Mira's ROOF-letter reasoning explained the mechanism and is gone, BUILDER rule 13).

## 6. Predicted result, failure modes and recoveries
- **Result:** a code made with 3 clicks the star way is read with 3 clicks the ring way (SLD → PIA); 3 more clicks the star way give VOG (shift +6 in total). The rooftop note WHD DW IRXU reads TEA AT FOUR. The keyless note GWNSL F UJSHNQ has key 5 (BRING A PENCIL); keys 4 and 6 give no word. All checked with `scratch/LO-1/s1-r9-LO-1/cipher.py`.
- **Expected-result model:** not needed (GUIDANCE §5.6 applies to a measured quantity; this result is a letter mapping, the same in every home). The only home-dependent error is a miscounted click, met by the start dots and the "count every click out loud" fix row. The productive failure is deterministic (VOG every time the star way is turned from the start dots), so it holds over every home.
- **Failure table:**

| symptom | cause | recovery (in the kit, no blade) |
|---|---|---|
| letters sit between two others | not clicked into a notch | turn on to the next click |
| wheel spins by itself or slips past its clicks | detent too soft (fit) | stop; before the next session the grown-up prints the inner disc L (firmer click) |
| pin falls out | pin loose (fit) | grown-up: one turn of tape round the pin and push it back in; still loose: stop, print pin L |
| wheel will not turn | centre too tight (fit) | grown-up turns it a few full turns by hand; still stiff: print the inner disc S |
| lost count | — | go back to the start: the two dots meet |
| nonsense when reading (designed failure) | turned the star way again | check start and counting, then try the other cards too (never names the way) |
| one letter wrong | skipped a letter | read one letter, write it, tick it |

## 7. Time
Print about 1.6 h, one plate (outer disc about 0.8 h, inner disc about 0.5 h, pin about 0.2 h), model estimate from `cad/check_mesh.json`; A1 mini: 2 plates, about 1.7 h. Prep 5 min (clear prints 2, test fit 3), get ready 2 min, session 30 min (6–8) or 45 min (9–12), clean-up 2 min: 39 min and 54 min, within the session caps. Light tier: 51.6 g ≤ 72 g; 1.59 h ≤ 3.6 h (model estimate).

## 8. Bill of materials
| part | function | size (mm) | est. g |
|---|---|---|---|
| outer disc | A–Z raised round the edge (7 mm tall), 26 notches round a central hub Ø28, start dot outside the A | Ø120 × 6.4 (base 3) | 29.8 |
| inner disc | A–Z raised facing the outer letters, 2 spring arms (1.6 mm) with a bump each that click into the hub notches, finger hole Ø14 with a raised star on one side (star way) and a raised ring on the other (ring way), start dot outside the A | Ø92 × 4 (disc 3) | 16.1 |
| pin | snap pin, knob Ø36 on a split shaft Ø8 with one ridge; clicks under the outer disc, pulls straight out | Ø36 × 15.5 | 5.7 |

PLA, flat, no supports, one plate on a 220 mm bed (all parts ≤ 120 mm). A1 mini: native fit (2 plates). Fit variants, qty 0: inner disc S (stiff wheel), inner disc L (slips past its clicks), pin S, pin L (`cad/print_notes.md`). A reprint or variant costs about 16 g and 0.5 h for an inner disc and about 6 g and 0.2 h for a pin (model estimates, `cad/check_mesh.json`). Key-card frame dropped (a folded scrap of paper does the job). The star and ring marks are neutral direction names: neither states the answer.
**Needed from home:** pencils (1); paper (1 A4 or Letter sheet). **Nice to have:** pencils (coloured, or say it); journey map (circle 33); markers (map and page 14); yoghurt pots (keep the parts); tape (one short piece, only if the pin falls out). All are HOME_KIT names; the result does not depend on any item's size.
**Top-up:** none (HUMAN_DIRECTIVES 31; ledger stays at EUR 32.70).
**Shrink pass / Heavy print:** not needed (light tier).
Judgement call (stage 2A): 2 spring arms instead of 26 spring bumps, one pin ridge instead of two, knob 36 mm instead of 32, because two opposite arms click on all 26 notches together with less to snap, a knob that stops on the hub cannot clamp the wheel (no "pushed too far"), and the knob must cover the solid disc beyond the arm slots to hold it on.

## 9. Safety notes
GUIDANCE rules applied, word for word:
- §7.1: "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer." (page 2)
- §7.1: "any part under 30 mm is trapped inside a printed part or handled by the adult" — every printed part is at least 30 mm across; a snapped spring arm or bump is the only small bit, binned at once (page 3).
- §7.3: "**Check before every session:** look over the thin printed parts (pins, clips, tips). If a piece has cracked or snapped off, bin the small piece straight away and reprint the part." — names the outer disc, inner disc, spring arms, pin.
- §7.3: "**Younger children in the house:** one under-3s sentence that names the broken bits (a snapped tooth, a cracked piece) and where small or loose parts are stored out of their reach" — snapped spring arm, cracked piece of the pin.
- §7.3: "**Who does what:** a 'You do: … / The child does: …' split"; "**Stop condition:** an explicit 'Stop if …' line" — names the outer disc, inner disc, spring arm, pin (the pin holds the discs); "**Story-world hazards:** every hazard the comic shows … is named here with its rule" — the roof terrace (railing); "**Clean-up and disposal**".
- No water, magnets, batteries, heat, pressure, tools or blades. Pinch point: the edge where the discs meet ("Fingers stay off the edge…", repeated in full on pages 7, 8, 9). Safeguarding line: "Secrets are for fun … no child keeps a secret from their grown-ups."
- Prompt rules applied (orchestrator's limits, not GUIDANCE): pages 2 and 3 at most 245.6 mm used (Lesson 90); no booklet says "tested" or "built"; standard items named by what they are and their size. No prompt line differed from GUIDANCE.

## 10. Curriculum fit
Indicazioni Nazionali: mathematics (counting in a cycle of 26, regularities), Italian/English (reading and writing short messages), technology (a simple coding device). NGSS practices: computational thinking (systematic trial of keys), constructing explanations; 4-PS4-3 pointer (patterns to transfer information).

## 11. Licence provenance
CAND-392 (a museum cipher-wheel activity, https://www.sciencemuseumgroup.org.uk/learning/resources/cipher-wheel, ledger CAND-w5-023; a scouting article, URL not recorded in `research/url_ledger.csv`): concept only. Redesign from concept: no geometry, text or images copied. The shift cipher is a public, centuries-old idea.

## 12. The answer and the story need
- Answer: see §6. Tokens: VOG, TEA AT FOUR, BRING A PENCIL, "ring way … PIA", "star way again … nonsense", "turn back the same number". Mechanism tokens: undo, move every letter back, cancel, 3 more, six places, shift back. Pages 7–10 show only coded words, blank tables and the cards; the answer appears only in the upside-down What to expect (page 10) and from page 11.
- Story need: only reading the note (ring way) gives TEA AT FOUR; without it nobody is at the bench at four and Signora Rosa is never met (page 12). Set-ups: the note on page 4, the key 3 on page 5.
- Guesses (page 6): Teo star way ("it worked the first time"), Pia either way ("3 clicks is 3 clicks"), Mira ring way ("I always pick the opposite of Teo"; right, for a silly reason).
- Recall (page 5): "A full turn brings a wheel back to where it started, tooth by tooth." Next Pull: Rosa's jar of dried lentils and a board of pins (MA-3, station 34).
- Glossary: key (not password, shift), click (not step, notch), star way / ring way (not clockwise, backwards), read a code (not decode, uncode).

## 13. Measurement procedure and expected values
No measuring tool. The child counts clicks for one full turn from the start dots and back (expected 26), with a finger on the inner disc, saying each click aloud; the child writes the number on page 7. Keys used: 3 (Pia, the note), 5 (the keyless note). Station numbers from `tools/ids.py`: LO-1 = 33, next Core MA-3 = 34.

## 14. Page plan and measured fit
Pages decided by `tools/page_ladder.py` (14). Draft: `scratch/LO-1/s1-r9-LO-1/skel.md` (every required line of pages 2–3, the turning line repeated in full on pages 7–9).

| page | used mm of 267 | free mm | free % | A4 pages | fits (the stop) | 10 % target (240.3 mm) |
|---|---|---|---|---|---|---|
| 2 | 176.2 | 90.8 | 34.0 | 1 | yes | met |
| 3 | 158.6 | 108.4 | 40.6 | 1 | yes | met |
| 7 | 205.7 | 61.3 | 23.0 | 1 | yes | met |
| 8 | 139.2 | 127.8 | 47.9 | 1 | yes | met |
| 9 | 207.0 | 60.0 | 22.5 | 1 | yes | met |
| 10 | 128.1 | 138.9 | 52.0 | 1 | yes | met |

SKELETON OK. Pages 2 and 3 use 176.2 and 158.6 mm, well under the 245.6 mm run limit (Lesson 90): room for Italian (+10 %) and for the real part tiles. Translations run 10 to 30 % longer than English; the fullest pages are 7 (205.7 mm) and 9 (207.0 mm), still 61 and 60 mm free. Page-by-page blocks: `contract.json` page_plan. Nothing points back to an earlier page; the turning rule is printed again where each step needs it.

## 15. What depends on what
26 letters = 26 notches (pages 2, 7, 10); the cipher direction (star way moves letters read on the inner ring forward: P → S with key 3) fixes every coded word in the booklet and must be built that way in CAD (stage 2A checks it); start dots at A on both discs; one pin ridge and the 36 mm knob (test fit, fix rows, 30 mm line); star way = counter-clockwise seen from above, read by finding the letter on the outer ring (CAD-checked, `cad/oracle.json`). Italian edition: re-make every coded word in Italian with the same keys (3 and 5).
