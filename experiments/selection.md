# Selection (U4.1): Core and Optional

**Source names (rule 37a).** Product, kit and site names below are factual references to the research candidate each item came from, cited by `CAND-###`; each candidate's URL and licence are in `research/candidates.jsonl`. Item titles used in the journey, index and booklets are the original titles in each `experiments/<id>/spec.md`.

Under `HUMAN_DIRECTIVES.md` 3, the programme is a flexible framework with two tiers.
- **Core:** 36 experiments, `MS-1`…`PL-2`. They are the year's spine: map stations, arcs, and batches built in journey order.
- **Optional:** 62 experiments, `MC+1`…`LO+5`. These are side-quests that branch from a Core station, tagged by band and difficulty.

Families pick their own path. They can do Core only, add side-quests, or filter by age band or difficulty (`design/JOURNEY.md`).

## Constraints checked (Core)
- **Count:** 36, within [30, 50].
- **Matrix rows:** every row has at least 2. R01 3, R02 5, R03 3, R04 3, R05 2, R06 5, R07 2, R08 4, R09 2, R10 3, R11 2, R12 2. While MS-1 is HELD, R11 has one shippable Core item (MS-2); the fix (ship MS-1, or promote Optional MS+3 to Core) is a human decision recorded in QUESTIONS.md Q-010.
- **MODIFY share:** 8/36 = 22 %, within the 40 % limit.
- **Bands:** 34 items serve both bands, as their specs state. MS-1 is 6–8 only, as its spec §2 states (9–12: sibling Logbook role, not a band variant). DY-5 and PL-2 were triaged 9–12 and are widened after the whole-year review: in DY-5 the 6–8 child chooses the next nose cap and predicts dive / glide / swoop with a picture before each adult launch; in PL-2 the 6–8 child predicts where the shadow tip will be at the next mark and marks it every 30 min. LO-2 is 9–12 only; Optional LO+4 (bead counter) is the 6–8 week-44 alternative.
- **Season-flagged:** 1 (PL-2 sundial, outdoor-warm), default week 45, or any later sunny rest stop (weeks 46–52); if moved before week 40, it uses the phone compass. This is within the buffer count. OP-1 and OP-2 were flagged "sunny day" and "rainy day" by the worker. Those are weather notes, not seasons: both work indoors.
- **Glider (rule 28a):** DY-5 *The Courtyard Glider*. It is an original segmented LW-PLA design with a PLA fallback. The concept comes from CAND-427 (OpenVSP PLA glider, no licence stated, so it is redesigned from concept) and from CAND-449 (rib-and-spar glider, Apache-2.0). The trim sequence follows CAND-453. Both bands take part: the adult prints and does the first launches, the 6–8 band trims and observes, and the 9–12 band measures the glide ratio.
- **Licence:** every Core item is redesigned from concept. Only CAND-178 (CC BY 3.0) and CAND-449 (Apache-2.0) are in allowed licences. No outside geometry is used; parts are original (rule 24).

## Core in journey order

| id | arc | title | source | verdict | row | bands | diff. |
|---|---|---|---|---|---|---|---|
| MS-1 | 1 The Hum Room | The Guess-then-Weigh Balance | CAND-482 (Notched-hanger bucket balance with paper-cup pans ) | KEEP | R11 | 6-8 (9–12: sibling Logbook role) | 1 |
| MC-1 | 1 The Hum Room | Gear Teeth Count | CAND-124 (Spur-Gear Ratio Demonstrator) | KEEP | R01 | 6-8,9-12 | 1 |
| MC-2 | 1 The Hum Room | The Cam That Makes Things Dance | CAND-174 (KiwiCo Monster Automaton (cardboard cam & follower) | MODIFY | R01 | 6-8,9-12 | 1 |
| MA-1 | 1 The Hum Room | Rollers That Aren't Round | CAND-377 (Book on Reuleaux rollers: constant-width platform ) | KEEP | R10 | 6-8,9-12 | 1 |
| MC-3 | 1 The Hum Room | Pulleys: Can a Wheel Help? | CAND-178 (Printable compound pulley system: wheel + single/d) | KEEP | R01 | 6-8,9-12 | 2 |
| MA-2 | 1 The Hum Room | Spinning Patterns | CAND-387 (Two-gear 3D-printed spirograph for a child (Valdis) | KEEP | R10 | 6-8,9-12 | 1 |
| FL-1 | 2 Water Upstairs | A Tornado in a Bottle | CAND-031 (Tornado Tube) | KEEP | R02 | 6-8,9-12 | 1 |
| FL-2 | 2 Water Upstairs | Float, Sink or Hover? | CAND-149 (Archie Variable-Volume Buoyancy Tool) | KEEP | R02 | 6-8,9-12 | 1 |
| FL-3 | 2 Water Upstairs | The Diving Squeeze | CAND-420 (Parametric 3D-printed PETG Cartesian divers with p) | MODIFY | R02 | 6-8,9-12 | 1 |
| FL-4 | 2 Water Upstairs | Lift with Water | CAND-006 (Hydraulic Lift) | KEEP | R02 | 6-8,9-12 | 2 |
| FL-5 | 2 Water Upstairs | Water Walks Uphill | CAND-147 (Hand-Crank Archimedes Screw) | KEEP | R02 | 6-8,9-12 | 2 |
| MS-2 | 2 Water Upstairs | The Dripping Clock | CAND-477 (Nested-container water clock calibrated with a sto) | KEEP | R11 | 6-8,9-12 | 1 |
| OP-1 | 3 The Stairwell | Upside-down Window | CAND-233 (Cardboard-box pinhole camera obscura (ANU Science)) | KEEP | R03 | 6-8,9-12 | 1 |
| OP-2 | 3 The Stairwell | Infinite Patterns | CAND-228 (Toilet-roll triangular-mirror kaleidoscope with tw) | KEEP | R03 | 6-8,9-12 | 1 |
| AC-1 | 3 The Stairwell | Straws that Sing | CAND-244 (Super-easy drinking-straw pan flute (Science Fun, ) | KEEP | R04 | 6-8,9-12 | 1 |
| AC-2 | 3 The Stairwell | Stretch a Note | CAND-246 (Shoebox rubber-band guitar tuned to Do-Re-Mi-Fa (U) | KEEP | R04 | 6-8,9-12 | 1 |
| AC-3 | 3 The Stairwell | The Dancing Pendulums | CAND-160 (Pendulum-Wave Demonstrator) | KEEP | R04 | 6-8,9-12 | 2 |
| OP-3 | 3 The Stairwell | Rainbow Catcher | CAND-230 (3D-printed high-resolution smartphone spectrometer) | MODIFY | R03 | 6-8,9-12 | 2 |
| DY-1 | 4 The Courtyard | Straw Rocket Range | CAND-211 (NASA JPL straw rocket design-and-measure activity) | KEEP | R06 | 6-8,9-12 | 1 |
| DY-2 | 4 The Courtyard | The Longest Spin | CAND-443 (Design-and-print spinning tops, longest-spin conte) | KEEP | R06 | 6-8,9-12 | 1 |
| EM-1 | 4 The Courtyard | The Invisible Pull Maze | CAND-322 (Shoebox-lid magnetic maze with magnet wand and pap) | MODIFY | R05 | 6-8,9-12 | 1 |
| DY-3 | 4 The Courtyard | Rubber-band Racer | CAND-181 (Design Squad Rubber Band Car with CD wheels (WGBH ) | MODIFY | R06 | 6-8,9-12 | 1 |
| DY-4 | 4 The Courtyard | The Stubborn Spinner | CAND-162 (Rattleback Spin-Reversal Experiment) | KEEP | R06 | 6-8,9-12 | 1 |
| DY-5 | 4 The Courtyard | The Courtyard Glider | CAND-427 (OpenVSPGlider: OpenVSP-designed PLA hand-launch gl) | MODIFY | R06 | 6-8,9-12 | 3 |
| CH-1 | 5 The Kitchen Lab | Cabbage Colour Detective | CAND-274 (Red cabbage chemistry (Kitchen Lab 4 Kids, Erasmus) | KEEP | R07 | 6-8,9-12 | 1 |
| BI-1 | 5 The Kitchen Lab | A Drop that Magnifies | CAND-267 (Water-drop lens on a tablet's front camera (Kitwar) | KEEP | R08 | 6-8,9-12 | 1 |
| CH-2 | 5 The Kitchen Lab | Hidden Colours in Ink | CAND-276 (Kitchen roll chromatography (RSC From kitchen to c) | KEEP | R07 | 6-8,9-12 | 1 |
| BI-2 | 5 The Kitchen Lab | Window on a Seed | CAND-282 (Seed viewer cup (KidsGardening)) | KEEP | R08 | 6-8,9-12 | 1 |
| BI-3 | 5 The Kitchen Lab | Yeast Breathes | CAND-302 (How yeast works: yeast vs control balloon bottles ) | MODIFY | R08 | 6-8,9-12 | 2 |
| BI-4 | 5 The Kitchen Lab | Listen to Your Heart | CAND-292 (Funnel-and-tube stethoscope: resting vs post-exerc) | KEEP | R08 | 6-8,9-12 | 1 |
| EM-2 | 6 The Rooftop | Which Way is North? | CAND-323 (Floating cork-and-needle compass (US National Park) | MODIFY | R05 | 6-8,9-12 | 1 |
| PL-1 | 6 The Rooftop | Draw the Shake | CAND-347 (Cereal-box seismograph with sand-weighted hanging ) | KEEP | R09 | 6-8,9-12 | 2 |
| LO-1 | 6 The Rooftop | The Secret Wheel | CAND-392 (Paper cipher wheel for Caesar-shift messages (Scie) | KEEP | R12 | 6-8,9-12 | 1 |
| MA-3 | 6 The Rooftop | Where Will the Lentils Fall? | CAND-383 (Galton board demo: Pascal's triangle and binomial ) | KEEP | R10 | 6-8,9-12 | 2 |
| LO-2 | 6 The Rooftop | Counting Without Fingers | CAND-402 (Self-similar mechanical binary counter with Geneva) | KEEP | R12 | 9-12 | 2 |
| PL-2 | 6 The Rooftop | Telling Time with the Sun | CAND-363 (From paper-model to 3D-printed equatorial, horizon) | KEEP | R09 | 6-8,9-12 | 2 |

## Borderline choices and reasons
- **MS-1 balance vs. CAND-214 postal balance:** MS-1 gets the simpler notched-hanger balance. It makes a gentle first build (difficulty 1, one sure result) that hosts the fit-gauge coupon. The postal balance becomes Optional MS+1.
- **MC-2 cam automaton (CAND-174):** the source is a commercial kit page. We take the concept only (cam and follower) and redesign the parts from scratch. No look, characters or text are reused (rule 37a).
- **FL-3 printed Cartesian divers (CAND-420) vs. CAND-198:** FL-3 is chosen because the printed diver *is* the experiment (ballast rings, predicted vs. measured). Its pressure comes only from a hand squeeze that releases when the hand lets go. The bottle is never left sealed under pressure. This is flagged for judge F.
- **EM-1 magnet maze (CAND-322):** one magnet, at least 25 mm, the year's shared €3 top-up, glued into a printed wand. EM-2 uses the same magnet.
- **OP-3 spectrometer (CAND-230):** the €2 diffraction-grating film is the only optics top-up in Core. It replaces a CD, which can splinter when cut.
- **BI-3 yeast (CAND-302):** the balloon is replaced by a cling-film dome and a bubble-count tube, so there are no balloon fragments for 6–8. Raised to difficulty 2 after the whole-year review: 9–12 counts bubbles per minute in three sugar conditions (middle value of three counts, table, CER), so Arc 5 reaches difficulty 2 in its last two weeks.
- **LO-2 binary counter (CAND-402):** 9–12 only, difficulty 2. It is the logic finale's stretch item, and LO-1 (cipher wheel) serves both bands in the same arc.
- **Dropped at selection:** CAND-198 (duplicate of FL-3), CAND-202 (sealed air pressure, rule 20), CAND-095 (duplicate of LO-1), CAND-015 (second levitation build), CAND-277 (repeats CAND-018 chemistry).

## Optional set

These are the top 5 KEEP or MODIFY items per matrix row with a triage score of at least 15, after the drops above. The glider family keeps one easier glider (DY+6 foam-plate, DY+7 printed dart). Each Optional item names the Core station it branches from. Top-ups in Optional items are listed per item and **do not count against the Core €40 budget (€25 until 2026-12-10)**. A family that chooses them sees the cost in the BOM box.

| id | branches from | title (source) | row | bands | diff. | top-up € |
|---|---|---|---|---|---|---|
| MC+1 | MC-1 | Pulley Crane / Motorized Winch (CAND-036) | R01 | 6-8,9-12 | 2 | 0 |
| MC+2 | MC-1 | Rack-and-Pinion Motion Converter (CAND-126) | R01 | 6-8,9-12 | 2 | 0 |
| MC+3 | MC-1 | Worm-and-Wheel Reduction Demonstrator (CAND-130) | R01 | 9-12 | 2 | 0 |
| MC+4 | MC-1 | Public-Domain Differential (CAND-138) | R01 | 9-12 | 3 | 0 |
| MC+5 | MC-1 | Triangle Tensegrity Structure (CAND-144) | R01 | 6-8,9-12 | 2 | 0 |
| MA+1 | MA-1 | Tetra volume / tetra measures (Arvind Gupta, film + PDF) (CAND-321) | R10 | 9-12 | 1 | 0 |
| MA+2 | MA-1 | Mathematical Drawing Machine (CAND-020) | R10 | 6-8,9-12 | 2 | 0 |
| MA+3 | MA-1 | Soap films on frames (Arvind Gupta Toys from Trash) (CAND-308) | R10 | 6-8,9-12 | 2 | 0 |
| MA+4 | MA-1 | Math kit family: Mathematical Bridges (CAND-119) | R10 | 6-8,9-12 | 2 | 0 |
| MA+5 | MA-1 | Multiple-Trammel Gear Mechanism (CAND-143) | R10 | 9-12 | 2 | 0 |
| MS+1 | MS-1 | Postal balance from trash (Arvind Gupta, Toys from Trash) (CAND-214) | R11 | 6-8,9-12 | 2 | 0 |
| MS+2 | MS-1 | Home Science Tools density measurement kit (spring scale + g (CAND-201) | R11 | 9-12 | 2 | 0 |
| MS+3 | MS-1 | Slinky spring scale hung from a weighted ruler, cup pan with (CAND-471) | R11 | 6-8,9-12 | 1 | 0 |
| MS+4 | MS-1 | Plastic trundle wheel with removable revolution counter and  (CAND-474) | R11 | 6-8,9-12 | 1 | 0 |
| MS+5 | MS-1 | Straw-sight protractor clinometer with plumb-bob string for  (CAND-476) | R11 | 9-12 | 1 | 0 |
| FL+1 | FL-1 | Brazo Hidráulico Educativo: cardboard 4-joint arm with 10 ml (CAND-421) | R02 | 9-12 | 3 | 0 |
| FL+2 | FL-1 | Hydraulic Claw (CAND-021) | R02 | 9-12 | 3 | 0 |
| FL+3 | FL-1 | Boat and the Beetle: clay-boat hull design and fair test (IE (CAND-196) | R02 | 6-8,9-12 | 1 | 0 |
| FL+4 | FL-1 | TT-Motor Peristaltic Pump (CAND-148) | R02 | 9-12 | 2 | 0 |
| FL+5 | FL-1 | KiwiCo Floating Fish balloons (oil / water / air) (CAND-191) | R02 | 6-8,9-12 | 1 | 0 |
| OP+1 | OP-1 | Polarization 101 (CAND-012) | R03 | 6-8,9-12 | 1 | 4 |
| OP+2 | OP-1 | Colorful Stress Patterns (CAND-013) | R03 | 6-8,9-12 | 2 | 0 |
| OP+3 | OP-1 | Printed friction-slider lens holders on an extrusion optics  (CAND-241) | R03 | 9-12 | 2 | 0 |
| OP+4 | OP-1 | Milk-carton pinhole camera tested against patterned flashlig (CAND-462) | R03 | 6-8,9-12 | 1 | 0 |
| OP+5 | OP-1 | Physics kit family: Vision Physics (CAND-078) | R03 | 6-8,9-12 | 1 | 0 |
| AC+1 | AC-1 | Double-pendulum chain wave machine on bifilar thread (3B Sci (CAND-245) | R04 | 9-12 | 2 | 0 |
| AC+2 | AC-1 | Scaled 3D-printed whistles (75-100%) measured with a smartph (CAND-489) | R04 | 9-12 | 1 | 0 |
| AC+3 | AC-1 | Cup-and-string telephone with slack vs taut test (Scientific (CAND-261) | R04 | 6-8,9-12 | 1 | 0 |
| AC+4 | AC-1 | Whirly tube pitch vs spin speed, with smooth-hose control an (CAND-465) | R04 | 9-12 | 2 | 0 |
| AC+5 | AC-1 | One-piece 3D-printed cantilever comb for sympathetic resonan (CAND-468) | R04 | 6-8,9-12 | 1 | 0 |
| EM+1 | EM-1 | 'Tuneable' levitating pencil: adjustable magnet spacing and  (CAND-333) | R05 | 9-12 | 2 | 0 (reuses the EM-1 magnet) |
| EM+2 | EM-1 | 3D-printed open-source rig for measuring force between perma (CAND-336) | R05 | 9-12 | 3 | 0 (reuses the EM-1 magnet) |
| EM+3 | EM-1 | Physics kit family: Magnipulation (CAND-079) | R05 | 6-8,9-12 | 1 | 0 (reuses the EM-1 magnet) |
| EM+4 | EM-1 | Physics kit family: Electrostatics (CAND-086) | R05 | 6-8,9-12 | 2 | 0 |
| EM+5 | EM-1 | Charge and Carry: foam-plate electrophorus with pie-pan plat (CAND-325) | R05 | 9-12 | 2 | 0 |
| DY+1 | DY-1 | STEM kit family: Projectile Cannon (CAND-107) | R06 | 6-8,9-12 | 2 | 0 |
| DY+2 | DY-1 | Mini popsicle-stick trebuchet with AA-battery counterweight  (CAND-186) | R06 | 9-12 | 2 | 0 |
| DY+3 | DY-1 | Pull-starter + 12:1 printed gear-train launcher for spinning (CAND-209) | R06 | 9-12 | 2 | 0 |
| DY+4 | DY-1 | Wind Generator, 055927 (CAND-044) | R06 | 6-8,9-12 | 2 | 0 |
| DY+5 | DY-1 | Physics kit family: Heat Transfer (CAND-076) | R06 | 6-8,9-12 | 1 | 0 |
| DY+6 | DY-1 | FPG-9 foam-plate glider with penny ballast, up-bent elevons  (CAND-453) | R06 | 6-8,9-12 | 1 | 2 |
| DY+7 | DY-1 | One-piece Fusion 360 plastic dart glider designed by a 7th g (CAND-451) | R06 | 9-12 | 2 | 0 |
| CH+1 | CH-1 | Oobleck: Bring Science Home (Scientific American) (CAND-280) | R07 | 6-8,9-12 | 1 | 0 |
| CH+2 | CH-1 | Separation techniques: colander, sieve, cloth cascade (RSC) (CAND-301) | R07 | 6-8,9-12 | 1 | 0 |
| CH+3 | CH-1 | Fizzy Tablet (CAND-018) | R07 | 6-8,9-12 | 2 | 0 |
| CH+4 | CH-1 | Magnetic molecular building kit (Prusa Education / UCT Pragu (CAND-271) | R07 | 9-12 | 2 | 0 |
| CH+5 | CH-1 | DIY crystal-growing kit: sugar, salt (hopper), Epsom, borax, (CAND-297) | R07 | 6-8,9-12 | 1 | 0 |
| BI+1 | BI-1 | Water-droplet microscope between two glass panes with foil m (CAND-242) | R08 | 6-8,9-12 | 1 | 0 |
| BI+2 | BI-1 | Bottle lung model with balloon diaphragm (KiwiCo DIY) (CAND-316) | R08 | 6-8,9-12 | 1 | 0 |
| BI+3 | BI-1 | Bug observation pod (Earth Rangers) (CAND-289) | R08 | 6-8,9-12 | 1 | 0 |
| BI+4 | BI-1 | The Beat Goes On: clay-and-toothpick pulse meter (TeachEngin (CAND-295) | R08 | 6-8,9-12 | 1 | 0 |
| BI+5 | BI-1 | Observation bee hotel with removable acrylic-covered nesting (CAND-303) | R08 | 6-8,9-12 | 2 | 0 |
| PL+1 | PL-1 | Pinhole Planetarium (CAND-046) | R09 | 6-8,9-12 | 2 | 0 |
| PL+2 | PL-1 | STEM kit family: Earthquakes (CAND-101) | R09 | 6-8,9-12 | 2 | 0 |
| PL+3 | PL-1 | Ten-part 3D-printed Sun-Earth-Moon-Venus orrery for teaching (CAND-346) | R09 | 9-12 | 2 | 0 |
| PL+4 | PL-1 | 3D-printed 'cute' membrane barometer on a jar (hackaday.io,  (CAND-207) | R09 | 9-12 | 2 | 0 |
| PL+5 | PL-1 | Catch the Wind: foil-muffin-cup anemometer on a cardboard cr (CAND-359) | R09 | 6-8,9-12 | 1 | 0 |
| LO+1 | LO-1 | Half-size 3D-printed binary marble adding machine (Don Schae (CAND-394) | R12 | 9-12 | 3 | 0 |
| LO+2 | LO-1 | 3D-printed Digi-Comp II replica (Mike Gardi, Instructables) (CAND-407) | R12 | 9-12 | 3 | 0 |
| LO+3 | LO-1 | Digi-Comp I 3-bit mechanical computer (1963 E.S.R.; Minds-On (CAND-390) | R12 | 9-12 | 3 | 0 |
| LO+4 | LO-1 | Popsicle-stick soroban-style abacus (Edward Barinque, via To (CAND-396) | R12 | 6-8,9-12 | 1 | 0 |
| LO+5 | LO-1 | Wooden push-stick NOT and OR gate boxes (Mechanical Computer (CAND-404) | R12 | 9-12 | 2 | 0 |

## Ranked reserve (top 10 for promotion)

1. CAND-218: 3D-printable Da Vinci catapult gift card (Brian Brocken) (R01, score 18)
2. CAND-022: Walking Robot (R01, score 17)
3. CAND-033: Bridges & Skyscrapers Models (R01, score 17)
4. CAND-035: Lever and Balance Models (R01, score 17)
5. CAND-129: Bevel-Gear Right-Angle Drive (R01, score 17)
6. CAND-132: External Geneva Indexing Mechanism (R01, score 17)
7. CAND-137: Two-Stage Planetary Gearbox (R01, score 17)
8. CAND-176: IET Education 'Investigating simple linkages' (card linkages) (R01, score 17)
9. CAND-179: Castle Crushing Catapults: 3D-printed catapult/trebuchet design challenge (LulzB (R01, score 17)
10. CAND-206: Paper Automata Phoenix: five-cam hand-cranked flapping bird (Instructables, Swap (R01, score 17)

The full reserve list (67 items) is in `experiments/selection.json`.
