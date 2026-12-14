---
exp_id: DY-5
code: DY-5            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Courtyard Glider"
tier: core
week: 29
arc: 4
row: R06
bands: [6-8, 9-12]
difficulty: 3
session_minutes: {6-8: 40, 9-12: 60}
print_hours: 2.8
filament_grams: 71
mass_model: corrected
mass_at_risk: true
source_candidates: [CAND-427]
licence_provenance: redesign-from-concept
status: stage2a
glider: true
---

# DY-5 — The Courtyard Glider

Pages: 14 (page ladder: adult 379.5 mm, instructions 689.9 mm)

> **Stage 1, run 7 (s1-r7-DY-5, 2026-12-10).** This block and §12–§14 are the stage-1 decisions; where an older line below differs, this block wins. `contract.json`, `content/DY-5/premise.md`, `model.py` and `expected.md` were written in this pass. **make_figs.py will set L10N_LABELS = True** (stage 3).
>
> - **Neutral part names:** cap 1, cap 2, cap 3 (one, two, three embossed dots; never "light / medium / heavy" in child text before page 11), wing panel, joiner, clamp (was "wing saddle"), tail (was "horizontal stabiliser"), fin, tail holder (was "tail mount"), card gauge, test strip. The balance chevron is called "the small arrow on the wing".
> - **One variable:** the cap. Kept the same: the launcher, the launch height, the gentle level push, the tail slot.
> - **Response:** the path shape (dive / glide / swoop, a picture card guessed before each launch and ticked after) is the result; the landing distance in **steps** is supporting evidence. **One step = one foot, heel touching the toe of the other foot** (about 20 cm for a 9–12 child; defined on page 8 where it is first counted). The DY-1 marked string is no longer used: DY-1 was redesigned (HUMAN_DIRECTIVES 29: the child blows one short puff through their own straw; no squeezed bottle), and this booklet never mentions a bottle.
> - **Balance-point targets (new):** cap 1 at 0.50, cap 2 at 0.30, cap 3 at 0.12 of the chord from the wing's front edge (was 0.50 / 0.34 / 0.15). Stage 2A sets the cap fills to reach these and reports the masses; the flight-weight limits (38 g LW-PLA, 47 g PLA, with cap 2, as built in stage 2A) stand.
> - **Grown-up trim before the session (new adult job):** with cap 2 on, weigh, then 3 gentle launches trying the middle tail slot then the other two; keep the best slot for the whole session. The child's fair test then changes only the cap.
> - **Judgement call:** the grown-up chooses the tail slot before the session, not the child during it, because the model (§13) shows cap 2 glides in only 62 % of simulated LW-PLA homes with a fixed middle slot and in 84 % with the grown-up's slot trim (PLA set: 43 % → 61 %); the 9–12 tail-slot trimming moves to Try this too (page 14).
> - **Judgement call:** the path shape, not the distance, is the result the story and the answer rely on, because a dive also covers ground: the cap 3 → cap 2 distance contrast is clear with three launches at nominal values but only marginal/not visible in many simulated homes (§13), while the shapes (cap 3 dives in 100 %, cap 1 swoops in 100 %, cap 2 glides in 84 % LW / 61 % PLA) are what the child sees.
> - **Guesses (rule 13, surface reasons only):** Pia cap 3, "heavier goes farther, like a thrown stone" (wrong); Teo cap 1, "light like a leaf, it floats" (wrong); Mira cap 2, "the middle one is often the safe one" (right, no mechanism). The prepared Mira reason ("the balance mark is at one third of the wing") stated the mechanism and is replaced.
> - **Story need:** the contest rule (page 5) is "reach the old bench, about 20 steps down the lane (page 4), and land on its belly, never nose-first"; only the child's flights find the cap that does it (cap 2, page 12).
> - **Recall (one sentence, MS-1 balance beam):** "A long beam tips to its heavy side. Balance it, and both sides sit level." (page 5; page 11: "Like the beam, the heavy nose tips down."). No DY-1 recall in child text.
> - **Option for a child who cannot do a physical step:** the grown-up launches, clicks the cap on or walks the lane while the child says what to do, makes the guess and the call (page 3, repeated in full on page 8).
> - **Eye safety, stated in full wherever launching happens (pages 3, 8, 9):** "Eyes: the round nose cap is on for every flight. Launch only along the empty lane, never towards a face. Everyone else stands behind the launcher until the launcher says "Clear!"." GUIDANCE §7.1, word for word: "anything that spins or flies is guarded and never aimed at a person". The 'eye protection not required' line of §9 below is dropped from the booklet (judgement: the blunt cap, gentle push and everyone behind the launcher are the guard; the booklet never invites someone to stand to the side).
> - **Household sizes checked against the parts:** skewer 3 to 4 mm thick (the clamp and caps have split bores for 2.5–4 mm plus a tape-shim turn), at least 25 cm long, cut to 24 cm; rubber bands 4 to 6 cm long laid flat (stage 2A must space the clamp's two band hooks so a 40–60 mm band stretches over the joiner: hook-to-hook path ≥ 90 mm and ≤ 140 mm, i.e. 1.1–1.8 × a 40–60 mm band's 80–120 mm loop); paper landing markers (a sheet folded in four, not socks: socks are not in HOME_KIT); kitchen scale reading 1 g (Nice to have since round 1; without it the 3-launch check decides). Not measured on real items: real skewers 2.5–4 mm (`print/fit_coupon/print_notes.md`).
> - **Top-up:** none (yearly Core cap EUR 40, HUMAN_DIRECTIVES 28; LW-PLA is recommended if owned, the PLA set is the stated default and flies the whole booklet; §8 judgement call).
> - **Difficulty:** stays 3 (selection record). No new device beyond the record: the slot trimming moved to the adult and to Try this too, which lowers the 9–12 load.
> - **Print tier:** light (as built: LW-PLA set ≈ 64 g, 2.7 h; PLA set ≈ 71 g, 2.8 h; ≤ 72 g and ≤ 3.6 h). Model estimates (stage 2A, cad/print_notes.md).

> **Stage 2A, run 7 (s2a-r7-DY-5, 2026-12-10). This block wins over every older line, including the stage-1 block.** CAD: `cad/dy_5.py`; numbers from `cad/oracle.json` (model estimates; nothing printed, weighed or flown).
>
> - **Glide rule (HUMAN_DIRECTIVES 25, Q-042.3), simulated homes (4000):** LW-PLA set: cap 1 swoops 98.2 %, **cap 2 glides 95.8 %**, cap 3 dives 100 % (cap 3 + tape 100 %): **met** (every cap ≥ 2/3 and fails in < 5 %). PLA set: 92.7 % / **83.9 %** / 100 %: two thirds met, but cap 2 fails in 16 % (11 % dive, 5 % swoop). **Judgement call: LW-PLA is the default set and the PLA set the fallback** (superseded for the booklet by fix-r7-DY-5-r2, §8: PLA set stated default, LW-PLA recommended if owned; top-up cap) (rule 28a keeps it flyable; the booklet says the PLA set may need the grown-up's next tail slot more often).
> - **What changed to reach it:** chord 80 → **95 mm** (wing area 0.0273 → **0.0322 m²**, span 352 mm); tail slots ±2° → **−3° / 0° / +3°**; cap 2 balance 0.30 → **0.32**; lighter tail holder; caps are solid with a hidden pocket (100 % infill), not infill-set.
> - **Balance as built (fraction of chord from the wing's front edge):** cap 1 **0.42**, cap 2 **0.32**, cap 3 **0.12** (cap 3 + 1 g tape 0.10); PLA set 0.42 / 0.32 / 0.12. Cap 1 cannot reach 0.50: with the shared outside the lightest cap (1.2 mm shell) is 7.5 g; the model still gives 98 % swoops. **Judgement call:** the arrow on the wing root marks 32 % ("about a third").
> - **Caps:** Ø 28 × 32, nose radius 14, socket 20 deep; pocket open on the back face 18.1 / 12.6 / 0 mm; **7.5 / 10.7 / 20.5 g** (model). Three raised dots on the side (1, 2, 3).
> - **Flight mass with cap 2 (model):** LW-PLA **37.5 g** (cap 1 34.2, cap 3 47.3); PLA **44.7 g** (41.5 / 54.5). **Flight-weight limits: 38 g or less (LW-PLA set), 47 g or less (PLA set)** (the LW limit is the mass at which the model still meets the rule: 95.5 % at 38 g).
> - **Clamp mark (card gauge, nose tip to the clamp's front face):** **101 mm LW-PLA set, 114 mm PLA set** (wing front edge 85 / 97 mm).
> - **Band hooks:** loop path over the joiner 137 mm: a 4 cm band stretches 1.71×, a 6 cm band 1.14×.
> - **Parts (names unchanged; wing panel now two files):** test strip, wing panel L, wing panel R, joiner (M; S/L variants), clamp, cap 1/2/3, tail, fin, tail holder; PLA set: wing panel L/R, tail, fin. Every part ≥ 30 mm.
> - **Skewer fit:** every bore 4.15 mm; thinner skewers get tape wound on until the part pushes on firmly (about 5 turns for 3.5 mm, 10 for 3 mm). No split bores.
> - **Print (model estimate):** LW-PLA path ≈ 64 g, ≈ 2.7 h; PLA path ≈ 71 g, ≈ 2.8 h; tool line 61.8 g / 2.03 h (stock settings everywhere). **Light tier.** A1 mini: native fit (2 plates). Caps print at 100 % infill.
> - **What to expect (model, LW-PLA):** cap 3 dives about 2 to 4 m; cap 2 dips, then glides, about 4 to 7 m (nominal 6.9 m; PLA set 5.9 m); cap 1 swoops, about 2 to 4.6 m, uneven.

## 1. Concept
A glider flies in a long, smooth glide only when its balance point (centre of gravity) is in the right place: too far forward and it dives, too far back and it noses up, slows, stalls and drops.
- **6–8:** the child is the test chooser and predictor; the ADULT does every launch. Before each launch the child chooses which nose cap to test next, clicks it on, and predicts with a picture card (dive / glide / swoop); after the adult's "clear", the child marks the landing and says whether the picture was right. The fine trimming (tail slots) is 9–12 only, so the episode stays difficulty 3. The one true sentence: "Where the glider balances changes how it flies: too heavy at the front, it dives."
- **9–12:** moving mass at the nose moves the balance point. The air pushes up on the moving wing and down on the tail; the glider is steady when the balance point sits a little behind the wing's front edge (about a third of the way back on this wing). Forward of that, the nose drops and it glides steeply and fast; behind it, the nose rises, the glider slows below flying speed (stalls) and drops, then repeats (a "swoop").

Science note (judge M): targets "a heavier glider flies farther" and "gliders are held up by the push you give them": the same glider flies differently with only the balance point moved, and the moving air under the wing holds it up.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | chooses which nose cap to test next and clicks it on; predicts each flight with a picture card (dive / glide / swoop) before each ADULT launch; after "clear", marks the landing with a paper marker; compares the card with what happened; never launches | assembles the glider (boom, tail, wings, nose cap); finds the balance point; trims; launches; measures; decides which cap is "right" |
| reading | read-aloud by the adult | reads alone |
| steps the child does | first adult launch: the heaviest cap with the extra nose tape; then find a way to make it glide (a "find a way to…" step: the child chooses the next caps); 3 caps × 3 adult launches; a picture card held up before each, a ✓ or ✗ after it; landing spots marked with a paper marker after "clear"; picks the cap that glides best | before the build, a 3-line design brief ("My glider must… I will change… I will know it works when…"); first launch: the heaviest cap with the extra nose tape; then 3 nose caps × 3 launches each; records distance and path shape (dive / glide / swoop); then fine-trims with the tail slot |
| 6–8 choice (changes the outcome) | chooses which nose cap the adult launches next and picks the dive / glide / swoop card before each launch | decides which cap is "right" and which tail slot to try |
| show someone | shows someone the three path shapes with their hand and says which cap made each | explains the balance point to someone by balancing the glider on a finger |
| prediction form | before each launch, pick a picture card: dive / glide / swoop | sentence + reason, and a sketch of each predicted path |
| why-it-works | contrast picture: nose too heavy dives, balanced glides, tail heavy swoops | Claim–Evidence–Reasoning using their table and path sketches |

## 3. Pedagogical devices used
- **POE:** predict each cap's flight path → launch → explain. Introduced MS-1.
- **5E:** episode spine.
- **CER (9–12):** Why It Works, with the child's own table.
- **Productive failure:** Pia's "just in case" glider: heaviest cap plus extra tape on the nose. It dives into the grass every time. Taking weight away (lighter cap, tape off) is the fix. This is Pia's Arc 4 growth moment (STORY_BIBLE §3). Introduced MS-1.
- **Fair test:** same launch height, same gentle push, same line, only the cap changes (DY-1, DY-3).
- **Dialogic prompts:** "Where does it balance now?", "What did the path look like just before it landed?", "What could we take away instead of add?"
- **Guided-discovery fading:** end of Arc 4: assembly is pictured, but trimming is open ("find the cap and the tail slot that give the longest smooth glide").

## 4. Builds on
- **Earlier episodes:** MS-1 (balance point: the balance beam's pivot ridge is reused as the balance check); DY-1 (launch fair test: change one thing, keep the push the same; three tries; clearing the lane with "Lane clear?" / "Clear!"); DY-3 (stored push vs. no motor; measuring distance on the floor).
- **Prerequisites for an optional entry:** not optional. A family that skipped MS-1 can balance the glider on two fingertips instead of the beam.

## 5. Episode premise
A paper aeroplane drifted across the courtyard, and Pia wants a "real" glider to win the neighbours' glide contest across the courtyard lane. The glider must be light, fly straight and land gently, so the children have to find the balance point that turns a dive into a glide. Closes Arc 4; the children return to the Hum Room to compare the arc's marks. Full premise: `content/DY-5/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** launched with a gentle level push (hand speed about 4–5 m/s, §7 flight budget) from shoulder height (about 1.3–1.5 m) in still air, the glider with the medium cap dips about 0.3–0.6 m while it picks up flying speed, then glides smoothly: roughly 4–7 m on the LW-PLA set, roughly 3–5 m on the heavier PLA fallback set. The heavy cap gives a steep, fast dive (2–4 m). The light cap gives a swoop: nose up, slow, drop, nose up again, and a short irregular distance. Distances are approximate; the shapes of the paths are the result to look for. If the medium cap also swoops on your glider, the next-heavier cap or one tail-slot change will fix it: that is trimming, not failure.
- **Designed expected failure (productive failure):** heaviest cap + extra nose tape → steep dive every launch. A family would not pick this naturally, so it is the explicit first launch (§2). Try-it-first: Try It says "Try it: heaviest cap and an extra strip of tape on the nose. Launch (adult, after 'clear'). What happens?" before the characters' panel. The characters' failure panel comes after that line, so the reader's own build can fail first; the recovery appears only in the If-it-doesn't-work box or the Story Return, not in the step text. Recovery: remove weight (lighter cap, tape off), re-check the balance point at the mark.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| dives steeply every time | balance point too far forward (nose too heavy) | change to a lighter cap; remove added tape; balance at the CG mark |
| swoops up, stalls, drops | balance point too far back (tail heavy) | heavier cap; or move the stab to the lower trim slot |
| turns sharply to one side | fin twisted, or wings not square in the joiner | check the joiner's keyed tongues are fully home (the key only fits one way); straighten the tail mount on the boom using the moulded flat |
| rolls over and spirals in | one wing heavier, or dihedral reversed | wings only fit right way up (keyed); weigh the halves on the kitchen scale (within 1 g); swap if one is badly heavier |
| wing pops off on landing | rubber band hold, by design | push the joiner back into the saddle and re-loop the band; check for cracks |
| sinks or dives steeply with every cap; flies only 1–2 m | too heavy for a gentle launch (over the flight budget), or launched too slowly or nose-down | weigh the assembled glider on the kitchen scale with the medium cap: ≤ 38 g (LW-PLA set) or ≤ 47 g (PLA set) (model estimates); if over, the adult re-tapes less and checks for a solid-printed part (reprint at the stock settings); an LW-PLA panel over 7 g: lower the flow and reprint; no scale: no extra tape, and the 3-launch check decides; launch level, from shoulder height, with a smooth push, never a throw; if the 3-launch check still fails, the week-29 station is Optional DY+6 (§7) |
| wing panel cracked | hard landing on stone (LW-PLA is brittle) | the adult retires the panel and reprints it (≈ 30 min); fly over grass where possible |
| LW-PLA part is heavy, glossy, not foamed | flow or temperature off on this printer | the adult prints the one-strip flow test, adjusts flow, reprints; or uses the PLA fallback set |
| wings will not slide onto the joiner | socket printed small (foaming swells LW-PLA) | the joiner has S/M/L tongues (−0.1/0/+0.1 mm); the grown-up prints the next smaller tongue size before the session (no sanding) |

## 7. Time
- **Printing (one path, LW-PLA or PLA fallback):** LW-PLA path ≈ 2.7 h, ≈ 64 g; PLA fallback path ≈ 2.8 h, ≈ 71 g (as built, model estimates; the plan below is superseded). Under the 5 h hard cap and inside the 72 g / 3.6 h design target. The adult chooses one path.
- **Flight budget (SET round 4, judge K; the first build must meet it).** The round-2 plan (flying mass ≈ 45–50 g on a 0.0205 m² wing, ≈ 22–24 g/dm²) needed about 7 m/s to fly, faster than the gentle, level push that §9 requires. The re-plan enlarges the wing and lightens the flying parts:
  - **Wing:** two panels 165 × 95 mm (each inside the 170 mm envelope, rule 28a) + joiner: area ≈ 0.0322 m² (3.22 dm²; stage 2A, was 0.0273 m²).
  - **Flight-weight limit** (assembled, medium cap, weighed on the kitchen scale at the first build): LW-PLA set **≤ 38 g** (≤ 11.8 g/dm²); PLA fallback set **≤ 47 g** (≤ 14.6 g/dm², under the 16 g/dm² ceiling). As built (CAD model): LW-PLA 37.5 g (cap 1 34.2 g, cap 3 47.3 g); PLA 44.7 g (41.5 / 54.5 g).
  - **Minimum flying speed** v = √(2 m g / (ρ S C_L)) with ρ = 1.225 kg/m³ and a flat-plate glide C_L ≈ 0.7 (≈ 0.8 near the stall): LW-PLA medium ≈ 5.2 m/s (4.9 m/s), PLA medium ≈ 5.7 m/s (5.3 m/s). The round-2 glider needed ≈ 7 m/s.
  - **Does a gentle push reach it?** A gentle, level push (the hand moves forward about an arm's length and lets go, never an overarm throw) releases at about 4–5 m/s. Released at 4.5 m/s from 1.4 m, the glider gains the missing speed by dipping Δh = (v² − 4.5²) / (2 g): ≈ 0.35 m for the LW-PLA set and ≈ 0.6 m for the PLA set, so it is flying at about 1.05 m and 0.8 m height. At a flat-plate glide ratio of about 5 that leaves roughly 4–7 m and 3–5 m of glide (§6). The dive / glide / swoop contrast comes from the balance point (cap 1 ≈ 42 % chord, cap 2 ≈ 32 %, cap 3 ≈ 12 %, as built), not from the launch speed, so all three shapes appear with the same gentle push.
  - **How the mass came down:** wing skin 0.8 → 0.55 mm on LW-PLA (two 0.28 mm layers) and 0.45 → 0.4 mm on the PLA fallback (two 0.2 mm layers), using the GUIDANCE single-perimeter flight-skin rule (≥ 0.4 mm; wall, layer height and measured mass recorded in `print_notes.md`); the nose pod is dropped (the caps socket straight onto the boom, so the cap is the only nose mass); joiner and saddle are cut to what carries load; a lighter tail (thinner skins, a smaller tail mount) needs less nose mass to balance; the light cap is skin-only. Masses: `scratch/js5/glider024.py` (hardware on the corrected `tools/check_mesh.py` model; flight skins by deposited volume at ≈ 0.6 g/cm³ foamed LW-PLA, the density the round-2 6 g panels imply, and 1.24 g/cm³ PLA).
  - **3-launch check (first build, before the booklet is written):** weigh the assembled glider (limit above), then 3 gentle launches with the medium cap from shoulder height in still air. Pass: at least 2 of 3 glide smoothly ≥ 3 m (PLA set) or ≥ 4 m (LW-PLA set), and the heavy cap dives. **If it fails, the documented fallback is Optional DY+6 *The Card-Plate Glider* as the week-29 Core substitute for both bands** (design/JOURNEY.md §4), until DY-5 is re-planned.
- **Mass and hours plan (corrected model; re-planned in SET round 2, then for the flight budget in SET round 4).** **Shrink pass:** 68 g, 2.5 h → 53 g, 2.1 h (PLA path; LW-PLA path 63 g, 2.3 h → 47 g, 1.8 h), driven by the flight budget above rather than the cap; the pre-correction 44 g / 3.2 h would be ≈ 55 g / 3.9 h. PLA hardware on the corrected model (0.85 mm skin + 20 % infill, 8 mm³/s; CAD must confirm): dihedral joiner ≈ 3.2 g, 0.09 h; wing saddle ≈ 3.2 g, 0.09 h; nose pod: none (−8 g); nose caps ≈ 3.6 g (light, skin only, 0 % infill), ≈ 7.1 g (medium, 20 %) and ≈ 12.2 g (heavy, 50 %), 0.64 h for three; tail mount ≈ 3.3 g, 0.09 h. PLA hardware ≈ 32.6 g, 0.91 h. The balance-mark gauge is not printed: it is a cut-out card on the booklet's parts page. Single-perimeter aerodynamic skins are not on the skin model, so their mass is the deposited volume and their hours are that volume at 8 mm³/s × 1.5 for the slow wall speed: LW-PLA path (two panels 11.2 g, stab 1.8 g, fin 0.7 g, flow-test strip 0.6 g ≈ 14.4 g) ≈ 0.60 h; PLA fallback (panels 16.3 g, stab 2.7 g, fin 1.1 g ≈ 20.0 g) ≈ 0.84 h. Plus 2 plates (0.3 h). Planned totals: LW-PLA path ≈ 47 g, 1.8 h; PLA path ≈ 53 g, 2.1 h. **Superseded by the CAD as built: LW-PLA set ≈ 64 g, 2.7 h; PLA set ≈ 71 g, 2.8 h (model estimates; solid caps 38.8 g).** Of this, the flying parts are the glider with one cap on (§7 flight budget); the other two caps and the flow strip stay on the ground.
- **Family session:** 9–12: 60 min (assembly 15, balance 10, predictions 5, 9 launches + recording 20, Story Return and stamp 10). 6–8: 40 min (story and first picture guess 10; the adult assembles the glider while the child checks it balances on the beam 5; 9 adult launches with a cap choice, a picture card and a landing mark each 15; compare the cards, Why It Works and stamp 10).
- **Adult prep:** 25 min: cut a skewer to 240 mm and snip off both points (blunt ends); at the first build, weigh the assembled glider against the flight-weight limit (§7) and do the 3-launch check; find a launch lane ≥ 12 m long, clear of people, ideally over grass, on a calm day (or a long corridor or hall); lay check every printed part for cracks.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| flow-test strip | one single-wall strip the adult prints first to tune LW-PLA flow on this printer (target wall ≈ 0.45 mm at flow ≈ 0.6 for active-foaming LW-PLA) | 100 × 20 × 15 | LW-PLA (adult) | — |
| wing panel L and R | segmented wing: two halves, each 165 mm span × 95 mm chord (stage 2A), flat-plate skin 0.55 mm (two 0.28 mm layers, single-perimeter flight-skin rule) with three low chordwise ribs and a spar ridge at 30 % chord; a closed rectangular socket (10.2 × 4.2 mm, 25 mm deep) at the root; a moulded CG chevron at 33 % chord on the root rib | 165 × 80 × 6 | LW-PLA (adult prints and handles); mass ≈ 5.6 g each | — |
| dihedral joiner | V-shaped joiner, 2 × 6° dihedral, with two keyed rectangular tongues (one chamfered corner = alignment feature: the wing fits only one way, right way up) and a stop shoulder; sits in the saddle; ≈ 3.2 g | 74 × 12 × 8 | PLA (joiners must be PLA/PETG, rule 28a) | tongue S/M/L = 10.0/10.1/10.2 × 4.0/4.1/4.2 mm (adjustable for LW-PLA swell) |
| clamp | slides onto the skewer (4.15 mm bore + tape shim) and holds the joiner in its saddle with one 4–6 cm rubber band over two hooks, so the wing pops off in a crash; front face at the card gauge's mark (101 mm behind the nose tip on the LW-PLA set, 114 mm on the PLA set); ≈ 3.3 g | 62 × 17 × 10 | PLA | — |
| nose caps (×3: light, medium, heavy) | slide-on caps with a hemispherical blunt nose of radius 14 mm (≥ 12 mm, rule 28a) and a 20 mm skewer socket, so a cap is the only nose mass (no nose pod); same outside shape, mass set by internal fill: ≈ 3.6 g (skin only), 7.1 g (20 %) and 12.2 g (50 %) on the corrected model; embossed 1, 2, 3 dots on the side (not colour-coded) | Ø 28 × 32 | PLA, 0 / 20 / 50 % infill | cap socket: split bore for 2.5–4 mm skewers + one tape-shim turn (adjustable) |
| horizontal stabiliser | flat tailplane 110 × 45 × 0.55 mm with a centre spar ridge; ≈ 1.8 g | 110 × 45 × 3 | LW-PLA | — |
| fin | flat fin 50 × 45 × 0.55 mm; ≈ 0.7 g | 50 × 45 × 3 | LW-PLA | — |
| tail holder | clip at the skewer's end with a fin slot and three tail slots (−3°, 0°, +3°) as the grown-up's trim; ≈ 3.7 g | 37 × 26 × 7 | PLA | — |
| balance-mark gauge | not printed (mass plan, §7): a cut-out card on the booklet's parts page marks 32 % chord on the root, the clamp position on the boom for each set, and checks the joiner is fully home | 80 × 30 card | paper | — |
| **PLA fallback set** | same interfaces as the LW-PLA parts (same socket, same slots): wing panels 165 × 95 at 0.4 mm skin (two 0.2 mm layers) with a spar ridge and two thin ribs ≈ 8.1 g each; stab 0.4 mm with a lighter spar ≈ 2.7 g; fin 0.4 mm ≈ 1.1 g | as above | PLA | — |

Rule 28a check: span 2 × 165 mm + joiner centre ≈ 354 mm, segmented, each part inside 170 mm; keyed tongue = stated alignment feature; joiners, spar ridge and nose are PLA; boom is a skewer; the PLA fallback wing panel (≈ 8.1 g) is ≤ 1.5 × the LW-PLA panel (≈ 5.6 g → limit 8.4 g); fallback tail ≈ 3.8 g vs LW ≈ 2.6 g (limit 3.9 g). Flying glider with the medium cap ≈ 37.5 g (LW-PLA, limit 38 g) or ≈ 44.7 g (fallback, limit 47 g) as built (CAD model) (§7 flight budget); to be confirmed by weighing at the first build. Nose radius 14 mm ≥ 12 mm. All parts print flat with no supports: the wing socket roof is a 10 mm bridge (≤ 20 mm); nose caps print dome-up. Aerodynamic skins use the rule 26/28a single-perimeter exception (≥ 0.4 mm): LW-PLA 0.55 mm (2 × 0.28 mm layers), PLA fallback 0.4 mm (2 × 0.2 mm layers), recorded in `print_notes.md` at CAD time with wall, layer height and measured mass.

**LW-PLA settings to record (adult):** active-foaming LW-PLA ≈ 245 °C, flow ≈ 0.6, outer wall ≈ 50 mm/s, part fan ≤ 30 %, retraction reduced, no automatic flow calibration, filament dried; passive (pre-foamed) ≈ 230 °C, flow ≈ 1 (per `print/compatibility.md`). Tune with the flow-test strip first.

**Home kit (equals booklet page 2, fix-r7-DY-5-r2).** Needed: 1 wooden skewer, 3 to 4 mm thick, at least 25 cm long (a grown-up cuts it to 24 cm with the kit scissors: score a ring and snap; both points off); filament: about 71 g PLA (PLA set, the default), or 64 g LW-PLA if the family already owns it (model estimates); 2 small rubber bands, 4 to 6 cm laid flat (1 + 1 spare); tape; 3 sheets of paper folded in four (landing markers); a pencil (slot dot and clamp line); scissors (the grown-up cuts out the card gauge and the picture cards); a clear lane, 12 m on grass on a calm day or at least 8 m indoors. Nice to have: a pencil for the child; journey map; coloured pencils or markers; yoghurt pot (keep the caps); a kitchen scale that reads 1 g (no scale: the 3-launch check). The balance check is two fingertips (step 11); the MS-1 balance beam is not listed.

**Top-up:** none. LW-PLA is not booked: it is "recommended if you already own it". The PLA set (rule 28a) is the stated default and flies the whole booklet with ordinary PLA, so a family buys nothing; page 2 states its caveat (cap 2 may dive in some homes, model estimate: 83.9 % glide vs 95.8 % LW-PLA).

> - **Judgement call (fix-r7-DY-5-r2, judge B r2):** LW-PLA is not booked as a top-up. The smallest LW-PLA spools on sale are 0.5 to 1 kg at about EUR 25 to 45 (conservative estimate; no sample size or per-gram seller sourced in research/), and the year's Core top-ups already total EUR 25.58 of the EUR 40 cap (release/topup_ledger.csv, HUMAN_DIRECTIVES 28): booking even EUR 15 would pass the cap. So option (b): the PLA set is the stated default (nothing to buy), LW-PLA is recommended if the family already owns it, page 2 says so with the cap-2 caveat, and the open question (the PLA default meets the glide rule's two thirds but not the < 5 % failure bar) is in scratch/orch_notes/DY-5_questions.md. This supersedes the stage-2A call "LW-PLA is the default set" for the booklet's wording; the model numbers are unchanged.

## 9. Safety notes (feeds the Grown-up check)
- **Launched parts (rules 21 and 28a, F15):** blunt nose cap, radius 14 mm, on every flight; never fly without a cap. Launch with a gentle, level push, never a hard throw, and never towards a person, pet, window or road. The lane is ≥ 12 m long and cleared; everyone else, including the 6–8 child who marks the landings, stands behind the launch line until the launcher calls "clear". Only one glider is in the air at a time. Eye protection: not required with the blunt nose, the gentle launch and everyone behind the launcher; if anyone has to stand to the side, they wear glasses or stand farther back. The adult inspects the glider for cracks after any hard landing and retires cracked parts.
- **LW-PLA (rule 17, F9):** printed by the adult only, in a ventilated room, at its higher temperature; children away from the printer. The adult handles the LW-PLA parts out of the printer, removes stringing and checks edges. LW-PLA breaks with crumbly edges: broken pieces are collected and binned by the adult.
- **Small parts (F13):** every part is ≥ 30 mm in its largest dimension (the smallest, the caps, are 32 mm; tail holder 37 mm; clamp 62 mm). Rubber bands stay on the glider. Shed fragments from a crash are collected by the adult. Younger children in the house: keep the glider on a high shelf; LW-PLA fragments are a choking risk.
- **Sharp tools (F14):** the adult cuts the skewer and snips both points off before the session; ends are blunt.
- **Magnets, batteries, heat, chemicals, water, pressure:** none.
- **What the adult does:** prints and inspects; prepares the skewer; chooses and clears the lane; stands at the launch line and keeps everyone behind it; asks "what could we take away?" rather than fixing the glider.
- **What the child does:** 9–12: assembles, balances, predicts, launches gently, measures, records, trims. 6–8: chooses which nose cap to test next and clicks it on, predicts with a picture card (dive / glide / swoop) before each launch, stands behind the launch line, marks the landing with a paper marker only after the adult calls "clear", compares; never launches.
- **What the adult does (6–8):** assembles the glider with the child watching, does every launch, calls "clear".
- **Clean-up:** collect all parts and any fragments; store the glider assembled on a high shelf, nose caps in a closed pot.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — forces and motion, balance and centre of gravity; technology — design, build, test and improve an object; mathematics — measure, compare data, draw a simple chart.
- **NGSS (K–6 practices):** planning and carrying out investigations; analysing data; designing solutions and optimising (engineering design, 3–5-ETS1-3: plan and carry out fair tests in which variables are controlled and failure points are considered). Content pointer: 3-PS2-1 (balanced and unbalanced forces).

## 11. Licence provenance
- Source candidate CAND-427: OpenVSPGlider by @rachat / jrrachat (https://github.com/jrrachat/OpenVSPGlider; project page https://stardance.hackclub.com/projects/36609). Licence: not stated (no LICENSE file in the repository), so nothing may be adapted.
- **Redesign from concept: no geometry, text or images copied.** The segmented flat-plate wing, keyed dihedral joiner, slide-on blunt nose caps and slotted tail mount are original designs. Only the general idea (a 100 %-infill nose mass that sets the balance point) is taken from the concept. LW-PLA settings come from the printer vendor's guidance recorded in `print/compatibility.md`.

## 12. Page plan (14 pages, decided by the page ladder)
Per `contract.page_plan` (all blocks required). 1 cover · 2 who's who, parts + card gauge, Needed / Nice to have, Grown-up check (plan, print, LW-PLA adult only, test fit, skewer, weigh and trim) · 3 Grown-up check continued (lane, supervision + You do / The child does, launching with the eye line in full, the cannot-do option, inspect + Stop if + bin bits, younger children, story-world hazard, clean-up, Ask don't tell) · 4 hook (paper aeroplane, contest, the old bench about 20 steps away) · 5 the belly rule, Pia's taped design, the recall · 6 three guesses + reader picks a card · 7 build steps 1–6 · 8 Try it 1 (cap 3 + tape, fingertip balance, launch; eye, launch and cannot-do lines in full; the step unit; the three picture cards) · 9 Try it 2 (three caps, fair test; eye and launch lines in full) + If it doesn't work · 10 What did you find, table, 9–12 Logbook, What to expect (upside down) · 11 characters' failure and the three caps, Why it works · 12 Story Return, Best Wrong Guess, arc look-back, Next Pull · 13 show someone, circle 24, stamp · 14 page-12 activity D (design your own glider) and Try this too (9–12: the tail slots). Read 1 to 14: no pointer back; every safety line a step needs is on its page.

## 13. Expected-result model (`model.py`, `expected.md`; effect sizes modelled, not bench-tested)
Point-mass glide with a trim condition (Cm = Cm0 − SM·CL); the grown-up's slot trim is modelled (best of three slots for cap 2). Nominal LW-PLA: cap 1 swoop 3.5 m, cap 2 glide 5.0 m, cap 3 dive 3.4 m, cap 3 + tape dive 3.4 m; PLA cap 2 glide 3.8 m. Simulated homes (500, all assumptions drawn at once): cap 3 dives 100 %, cap 3 + tape dives 100 % (the designed failure is robust, not marginal), cap 1 swoops 100 %, cap 2 glides 84 % (LW-PLA) / 61 % (PLA). Distance contrast cap 3 → cap 2 (three launches): clear 34 % / marginal 26 % / not visible 40 % (LW-PLA); so distance is supporting evidence only and the shape is the result (Judgement call above). Worst case of every assumption at once: cap 2 glides only about 3.0 m and can swoop: the help row (a cap with more dots, or the grown-up moves the tail to the next slot) covers it, and a glider that fails the grown-up's 3-launch check falls back to Optional DY+6 for the week. The PLA set's 61 % is the weakest number: reported, not a stop (HUMAN_DIRECTIVES 25 applies to measured effects; here the shape is the response); stage 2A should keep the PLA set as light as the flight budget allows.

**Stage 2A update (CAD as built, `model.py` re-run by `tools/expect.py`):** balance 0.42 / 0.32 / 0.12, flight mass 37.5 g LW-PLA / 44.7 g PLA with cap 2, wing area 0.0322 m², tail slots ±3°. Nominal LW-PLA: cap 1 swoop 3.5 m, cap 2 glide 6.9 m, cap 3 dive 3.4 m (PLA cap 2 glide 5.9 m). Simulated homes (`cad/oracle.json`, 4000): LW-PLA cap 3 dives 100 %, cap 2 glides 95.8 %, cap 1 swoops 98.2 % (rule met); PLA 100 / 83.9 / 92.7 % (two thirds met, cap 2 fails in 16 %). The older percentages above are stage 1.

## 14. Measured page fit (`tools/page_skeleton.py`, skeleton `scratch/DY-5/s1-r7-DY-5/skel.md`)
| page | used mm of 267 | free mm | free % | fits | 10 % target (240.3 mm) |
|---|---|---|---|---|---|
| 2 | 236.8 | 30.2 | 11.3 | yes | met |
| 3 | 142.7 | 124.3 | 46.5 | yes | met |
| 7 | 190.7 | 76.3 | 28.6 | yes | met |
| 8 | 167.7 | 99.3 | 37.2 | yes | met |
| 9 | 159.6 | 107.4 | 40.2 | yes | met |
| 10 | 171.9 | 95.1 | 35.6 | yes | met |

SKELETON OK. Page 2 has the least room (30 mm free): translations run 10–30 % longer, so page 2 is the first to overflow in an edition; stage 2B may move the "Weigh and trim" block to the top of page 3 (124 mm free) if page 2 grows. Page ladder: `DECIDED: DY-5 has 14 pages (1 penalty point)`.
