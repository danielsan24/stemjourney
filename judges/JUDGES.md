# Judges — final panel (U4.0)

Status: final for U4.0 (worker j0, 2026-10-26). Supersedes `judges/JUDGE_PANEL_DRAFT.md`.
Sources: `MASTER_PROMPT.md` §3.3–3.8, §5, §6.4, §7; `HUMAN_DIRECTIVES.md`;
`judges/JUDGE_PANEL_DRAFT.md`; `judges/perplexity_evidence.md` (the "evidence file");
`design/GUIDANCE.md`.

## 0. How to use this file

**Panel.** 15 independent judges. Ten come from the draft: A, B, C, D, E, F, G, H, K, L. Five
were added on the human's directive of 2026-10-26: M, N, P, Q, R. Each judge scores one
dimension from 1 to 5. F and L are PASS/FAIL checklists and score 5 (all items PASS) or 1 (any
item FAIL). Verdict JSON follows `MASTER_PROMPT.md` §5 and is written to
`judges/verdicts/<item>/round-N/<letter>.json`.

**Scores.** The 5, 3 and 1 anchors are defined per judge.
- **4** = every 5-anchor criterion is met except minor polish that a reader would not notice
  in use. Each such polish item goes in `non_blocking`.
- **2** = at least one 1-anchor criterion is present, but the episode is still usable with
  heavy adult rescue.
- **Scoring by the lowest criterion.** When criteria at different levels are met, the score
  is set by the lowest level reached on any criterion. Example: three 5-criteria and one
  3-criterion score 3.
- **Blocking fixes.** Every `blocking_fixes` entry names a file, a section or page, and the
  exact change (MASTER_PROMPT §7).

**What the evidence can and cannot do.** The evidence file opens with a strength-of-evidence
table. It states that its scores are "a proposed practitioner rubric, informed by the cited
evidence — not a published research cut-off". It also states that the ages, session caps and
formats are programme requirements, not research optima. This file keeps that honesty:
- Every anchor criterion carries a basis tag.
  - **[ext]** means it rests on a finding cited in the evidence file. The citation key below
    gives the source, the year, the evidence section and the link.
  - **[proj]** means `basis: project guidance, not external evidence`. These anchors come from
    `MASTER_PROMPT.md`, `GUIDANCE.md` or `HUMAN_DIRECTIVES.md`.
- **Numbers.** Every numeric threshold is either traced to a cited source or labelled
  *project parameter — practitioner rule of thumb*. The evidence file says repeatedly that no
  universal words-per-page, minutes, clearance, step-count or failure-rate figure was located.
  So almost every number here is a project parameter, and it is labelled as one.

**Strength of evidence per dimension, as stated in the evidence file:**

| Dim | Strength | Dim | Strength |
|---|---|---|---|
| A Printability | moderate (calibration); thin (universal tolerances) | G Learning | strong (supported inquiry); moderate (home format) |
| B Material minimalism | thin | H Journey coherence | moderate (cumulative learning); thin (map, sequence) |
| C Engagement | moderate | K Reproducibility | thin |
| D Visual story | moderate | L Licence | strong (obligations); thin (originality distance) |
| E Written story | moderate (coherence, text complexity); thin (voice, joy, endings) | F Safety | strong (established hazards) |

The table has no rows for the new judges M, N, P, Q and R. Judging from the sections each one
draws on, the strength is:
- **M:** moderate, from §G, §E and §6. There is no dedicated misconception literature in the
  file.
- **N:** moderate, from §9.
- **P:** thin, from §9 and §10.
- **Q:** moderate. The principles come from §7; the instruction conventions are practitioner
  rules.
- **R:** thin. §7 found no font-size rule, so the layout rules are WCAG-style practitioner
  rules; §11 is moderate for representation.

### 0.1 Citation keys (all from `judges/perplexity_evidence.md`; no other sources are used)

Names are given as the evidence file gives them. Where it gives no author, none is guessed.
"Ev §" is the section of the evidence file; `[^1_n]` is its footnote.

| Key | Source as given in the evidence file | Ev § | Link |
|---|---|---|---|
| NIST13 | National Institute of Standards and Technology (2013). *NIST Additive Manufacturing Test Artifact* | A, K, 13 | [^1_1](https://www.nist.gov/el/intelligent-systems-division-73500/production-systems-group/nist-additive-manufacturing-test) |
| PROC23 | "Accuracy of FDM PLA Polymer 3D Printing Technology Based on Tolerance Fields" (2023). *Processes* 11(10), 2810 | A, 13 | [^1_2](https://www.mdpi.com/2227-9717/11/10/2810) |
| PRUSA-M | Prusa Research (n.d.). *Modeling with 3D printing in mind* | A, 13 | [^1_26](https://cdn.help.prusa3d.com/ja/article/modeling-with-3d-printing-in-mind_164135?product=core-one-l) |
| PRUSA-F | Prusa Research (n.d.). Food-safe FDM printing; PLA material page | 13 | [^1_67](https://help.prusa3d.com/article/food-safe-fdm-printing_112313?product=mk2-5s), [^1_68](https://help.prusa3d.com/article/pla_2062?product=mk2-5) |
| CFAB | colorFabb (n.d.). *LW-PLA Natural: material and printing guidance* | A, 13 | [^1_3](https://colorfabb.com/lw-pla-natural), [^1_27](https://colorfabb.com/blog/tag/foaming) |
| SPIE-FDM | Comparison of dimensional accuracy between commercial and professional FDM 3D printers (SPIE proceedings; no author or year given) | 13 | [^1_66](https://www.spiedigitallibrary.org/conference-proceedings-of-spie/13814/3083269/Comparison-of-dimensional-accuracy-between-commercial-and-professional-FDM-3D/10.1117/12.3083269.full) |
| NSTA20 | NSTA, publisher (2020). "Bridging the Gap." *Science and Children* | B, K, 10 | [^1_4](https://www.nsta.org/science-and-children/science-and-children-julyaugust-2020/bridging-gap) |
| VTT24 | "Virtual Teaching Together: engaging parents and young children in STEM activities" (2024). *Frontiers in Psychology* 1334195 (ages 3–5: adjacent) | B, K, 9, 10 | [^1_5](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1334195/full) |
| NGSS-ETS | Next Generation Science Standards (2013). *3–5-ETS1 Engineering Design* | B, C | [^1_28](https://www.nextgenscience.org/dci-arrangement/3-5-ets1-engineering-design) |
| NGSS-F | Next Generation Science Standards (2013). *Appendix F: Science and Engineering Practices* | G, C, 8, 9 | [^1_20](https://www.nextgenscience.org/sites/default/files/resource/files/Appendix%20F%20%20Science%20and%20Engineering%20Practices%20in%20the%20NGSS%20-%20FINAL%20060513.pdf) |
| NGSS-K5 | Next Generation Science Standards (2013). *Grades K–5 by Topic* | H, 15 | [^1_21](https://www.nextgenscience.org/sites/default/files/K-5Topic.pdf) |
| PATALL08 | Patall, Cooper & Robinson (2008). Effects of choice on intrinsic motivation: meta-analysis. *Psychological Bulletin* 134(2) | C, E, 15 | [^1_6](https://doi.org/10.1037/0033-2909.134.2.270) |
| HIDI06 | Hidi & Renninger (2006). The four-phase model of interest development. *Educational Psychologist* 41(2) | C, E, H | [^1_14](https://doi.org/10.1207/s15326985ep4102_4) |
| DECI99 | Deci, Koestner & Ryan (1999). Meta-analytic review of extrinsic rewards. *Psychological Bulletin* 125(6) | C, 8 | [^1_7](https://doi.org/10.1037/0033-2909.125.6.627) |
| TINK23 | "Promoting children's STEM learning at home through tinkering and storytelling" (2023). *Frontiers in Psychology* 1146063 (62 families, ages 4–10) | C, 6 | [^1_8](https://www.frontiersin.org/articles/10.3389/fpsyg.2023.1146063/full) |
| LATINE | Study of 52 Latine parent–child dyads, mean age 7.69 (no title or year given) | 6 | [^1_45](https://doi.apa.org/doi/10.1037/dev0001648) |
| TAKACS18 | Takacs & Bus (2018). How pictures in picture storybooks support story comprehension. *J. Exp. Child Psychology* 174 | D, 7 | [^1_11](https://doi.org/10.1016/j.jecp.2018.04.013) |
| RICHTER16 | Richter, Scheiter & Eitel (2016). Signaling text–picture relations: meta-analysis. *Educational Research Review* 17 | D, 7 | [^1_9](https://doi.org/10.1016/j.edurev.2015.12.003) |
| SUND20 | Sundararajan & Adesope (2020). Keep it coherent: seductive details meta-analysis. *Educ. Psych. Review* 32 | D, 7 | [^1_10](https://doi.org/10.1007/s10648-020-09522-4) |
| ALPIZAR20 | Alpizar, Adesope & Wong (2020). Meta-analysis of the signaling principle. *ETR&D* 68 | 7 | [^1_49](https://doi.org/10.1007/s11423-020-09748-7) |
| SD26 | 2026 seductive-details meta-analysis (no author given) | 7 | [^1_50](https://link.springer.com/article/10.1007/s10648-025-10099-z) |
| BIAN17 | Bian, Leslie & Cimpian (2017). Gender stereotypes about intellectual ability emerge early. *Science* 355 | D, 11 | [^1_30](https://www.princeton.edu/~sjleslie/) |
| MASTER17 | Master, Cheryan, Moscatelli & Meltzoff (2017). Programming experience promotes higher STEM motivation among first-grade girls. *JECP* 160 | 11 | [^1_63](https://doi.org/10.1016/j.jecp.2017.03.013) |
| DOSCI19 | "Children lose confidence in their potential to 'be scientists,' but not in their capacity to 'do science'" (2019). *Developmental Science* 22 (ages 6–11) | E, 11 | [^1_32](https://www.princeton.edu/~sjleslie/Children%20Lose%20Confidence%20in%20their%20Potential%20to%20be%20Scientists.pdf) |
| KELEMEN14 | Kelemen, Emmons, Seston Schillaci & Ganea (2014). Natural selection picture-storybook intervention. *Psychological Science* 25(4) (ages 5–8) | E, 6 | [^1_12](https://doi.org/10.1177/0956797613516009) |
| CCSS12 | Common Core State Standards Initiative (2012). *Supplemental information for Appendix A: New research on text complexity* | E, 7 | [^1_13](https://www.thecorestandards.org/assets/E0813_Appendix_A_New_Research_on_Text_Complexity.pdf) |
| CCSS-3F | Common Core State Standards. *Measuring text complexity: three factors* | E | [^1_35](https://www.thecorestandards.org/ELA-Literacy/standard-10-range-quality-complexity/measuring-text-complexity-three-factors/) |
| READF | Readability-formula critique ("formulas miss meaning, cohesion and knowledge demands"; no author given) | E, 7 | [^1_34](https://pmc.ncbi.nlm.nih.gov/articles/PMC10027808/) |
| ANTHRO | Anthropomorphic-explanation caution, younger children learning about animals (no author given) | E, 6 | [^1_33](https://pmc.ncbi.nlm.nih.gov/articles/PMC3989584/), [^1_48](https://pmc.ncbi.nlm.nih.gov/articles/PMC4639599/) |
| LAZ16 | Lazonder & Harmsen (2016). Meta-analysis of inquiry-based learning: effects of guidance. *Review of Educational Research* 86(3) (72 studies) | G, K, 9 | [^1_18](https://doi.org/10.3102/0034654315627366) |
| KLAHR04 | Klahr & Nigam (2004). The equivalence of learning paths in early science instruction. *Psychological Science* 15 | G | [DOI](https://doi.org/10.1111/j.0956-7976.2004.00737.x), [^1_19](https://psycnet.apa.org/record/2004-19005-004) |
| LONG07 | "Direct instruction vs. discovery: The long view" (2007). *Science Education* | G | [^1_40](https://doi.org/10.1002/sce.20194) |
| PHYSVIRT | Physical-versus-virtual materials caution (no author given) | G | [^1_41](https://onlinelibrary.wiley.com/doi/10.1002/tea.20152) |
| REFL21 | "Advancing opportunities for children's informal STEM learning transfer through parent–child narrative reflection" (2021). *Child Development* 92(5) | H, 6, 8 | [^1_22](https://academic.oup.com/chidev/article/92/5/e1075/8254825) |
| ACS | American Chemical Society, Committee on Chemical Safety (n.d.). *Safety in the Elementary (K–6) Science Classroom* | F, 9, 12 | [^1_17](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/safety-in-the-elementary-science-classroom.pdf) |
| CPSC-SP | U.S. CPSC (n.d.). *Small Parts Ban and Choking Hazard Labeling* | F, 12 | [^1_15](https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-for-Toys-and-Childrens-Products) |
| CPSC-ED | U.S. CPSC (n.d.). *Safety Education Materials* (balloons, batteries) | F, 12 | [^1_37](https://www.cpsc.gov/Safety-Education/Safety-Education-Materials) |
| CPSC-MAG | U.S. CPSC (n.d.). *Magnets FAQs* | F, 12 | [^1_16](https://www.cpsc.gov/FAQ/Magnets-FAQs) |
| CDC25 | Centers for Disease Control and Prevention (2025). *Preventing Drowning* | F, 12 | [^1_38](https://www.cdc.gov/drowning/prevention/index.html) |
| NYCACS | New York City Administration for Children's Services (n.d.). *Water Safety* | 12 | [^1_65](https://www.nyc.gov/site/acs/child-welfare/water-pool-safety.page) |
| NIOSH23 | NIOSH (2023). *Approaches to Safe 3D Printing*, DHHS Pub. 2024-103 | F, 12, 13 | [^1_39](https://www.cdc.gov/niosh/publications/numbered/2024-103.html), [^1_36](https://www.cdc.gov/niosh/bulletin/2024/safe-3d-printing.html) |
| POISON | Poison-control article on vinegar ("never mix vinegar with chlorine bleach"; no author given) | 12 | [^1_64](https://www.poison.org/articles/vinegar-164) |
| ASF-APPLY | Apache Software Foundation (n.d.). *Applying the Apache License, Version 2.0* | L, 14 | [^1_43](https://www.apache.org/legal/apply-license) |
| ASF-3P | Apache Software Foundation (n.d.). *ASF 3rd Party License Policy* | L, 14 | [^1_24](https://www.apache.org/legal/resolved.html) |
| CCBY40 | Creative Commons (2013). *Attribution 4.0 International: Legal Code* | L, 14 | [^1_23](https://creativecommons.org/licenses/by/4.0/legalcode.txt) |
| CC-LIC | Creative Commons. *About CC licenses* (ND, NC) | 14 | [^1_44](https://creativecommons.org/share-your-work/use-remix/cc-licenses/) |
| OSHWA | Open Source Hardware Association (n.d.). *Open Source Hardware: May and Must* | L, 14 | [^1_25](https://oshwa.org/resources/open-source-hardware-may-and-must/) |
| ARDUINO | Arduino trademark dispute and settlement (press reports) | 14 | [^1_69](https://hackaday.com/2016/10/01/arduino-vs-arduino-arduino-won/), [^1_70](https://www.edn.com/arduino-branches-put-aside-differences-to-merge-as-one-company/) |
| LOUBIE | Loubie/Thingiverse–eBay noncommercial-licence controversy (press report) | 14 | [^1_71](https://3dprint.com/121759/mmf-new-auto-labelling/) |
| SAILER20 | Sailer & Homner (2020). The gamification of learning: a meta-analysis. *Educ. Psych. Review* 32 | 8 | [^1_51](https://doi.org/10.1007/s10648-019-09498-w) |
| ABRAM13 | Abramovich, Schunn & Higashi (2013). Are badges useful in education? *ETR&D* 61 | 8 | [^1_52](https://doi.org/10.1007/s11423-013-9289-2) |
| HADEN14 | Haden, Jant, Hoffman, Marcus, Geddes & Gaskins (2014). Supporting family conversations and children's STEM learning in a children's museum. *ECRQ* 29(3) | 9 | [^1_56](https://doi.org/10.1016/j.ecresq.2014.04.004) |
| PCI25 | "The quality of parent–child interactions in science…: a systematic review" (2025). *Review of Education* (81 studies, mixed associations) | 9 | [^1_54](https://doi.org/10.1002/rev3.70067) |
| BONA11 | Bonawitz, Shafto, Gweon, Goodman, Spelke & Schulz (2011). The double-edged sword of pedagogy. *Cognition* 120(3) (preschool) | 9 | [^1_57](https://doi.org/10.1016/j.cognition.2010.10.001) |
| QUIZ | Source behind "do not turn every pause into a quiz" (no author given) | 9 | [^1_59](https://academic.oup.com/chidev/article/90/5/e598/8257384) |
| TAKEOVER | Source behind "do not take over construction to produce a polished result" (no author given) | 9 | [^1_60](https://public-pages-files-2025.frontiersin.org/journals/education/articles/10.3389/feduc.2025.1568153/pdf) |
| WHITE17 | White, Prager, Schaefer, Kross, Duckworth & Carlson (2017). The "Batman Effect". *Child Development* 88 (ages 4 and 6; 10-minute task) | 9, 15 | [^1_61](https://doi.org/10.1111/cdev.12695) |
| MUSEUM8 | 8-week museum-linked programme, ages 5–9 (no author given) | 10 | [^1_62](https://journals.sagepub.com/doi/10.1177/14687984251379603) |
| HOFF96 | Hoffner (1996). Children's wishful identification… *J. Broadcasting & Electronic Media* 40(3) (ages 7–12) | 15 | [^1_72](https://doi.org/10.1080/08838159609364360) |
| BOND14 | Bond & Calvert (2014). Parents' perceptions of children's parasocial relationships. *J. Children and Media* | 15 | [^1_46](https://doi.org/10.1080/17482798.2014.890948) |

---

## A — Printability

**Remit.** Real `.stl` and `.3mf` files exist for every part. They validate, and they print
without supports on all four target printers, within the envelope and within the time and
filament caps. Fits survive machine-to-machine variation. LW-PLA parts carry settings, a test
strip and a separately designed PLA fallback.

**Inputs** (rule 30, plus the files A needs):
- the artefact
- `judges/JUDGES.md` (letter A)
- `design/GUIDANCE.md`
- `experiments/<id>/cad/` (sources, `.stl`, `.3mf`, `print_notes.md`)
- `tools/check_mesh.py` output for each part
- `print/compatibility.md`
- the BOM in `spec.md`
- `cad/out/a1mini/` (plates) and the `a1mini` block of `cad/check_mesh.json`; `print/a1mini.md`

**Questions.**
1. Do all meshes validate (watertight, one body, within the envelope, overhang ≤ 45°,
   bridge ≤ 20 mm, walls ≥ 1.6 / 1.2 mm), and does the episode stay within the hard cap (5 h, 90 g), and if it is above the 72 g / 3.6 h design target, does spec §8 record a credible shrink pass (HUMAN_DIRECTIVES 9)?
2. Is every fit dimension a named parameter, in the right fit class, with +0.15 mm
   compensation where a bought object goes in a bore, an adjustable feature, and a fit that
   holds at ±0.15 mm?
3. Is printability *documented as verified*, not just asserted? This means: every printer in
   `print/compatibility.md` has a verified bed and a stock profile for the filament used. For
   LW-PLA it also means recorded temperature and flow, a test strip, and a PLA fallback whose
   mass is ≤ 1.5 × the LW-PLA version.
4. **A1 mini (HUMAN_DIRECTIVES 15).** Does every printed part, in its stated print orientation and with any brim or skirt its print notes ask for, fit the A1 mini printable area of 180 × 180 × 180 mm stated by the manufacturer (https://bambulab.com/en/a1-mini/tech-specs, checked 2026-11-26; figures in `tools/a1mini.py`), using the full 180 mm (no edge margin), with A1 mini plate layouts in `cad/out/a1mini/`, or, if any part is longer, does the episode ship a separate A1 mini version ("A1 mini: separate version, fits kept"), with its own plates, named in the booklet's printing note? An A1 mini version is never made by scaling meshes. It is rebuilt from the parametric source: overall sizes may shrink so that the longest part just fits 180 mm, but every fit keeps its native value: every hole, peg, slot, snap and clearance, and every dimension that meets an object we do not print. The full 180 mm is still used, with no edge margin, and more plates or more print time on the smaller bed are accepted. Wherever possible the native design itself fits 180 mm, so that no separate version is needed. (human, 2026-11-26, HUMAN_DIRECTIVES 18; `tools/cad_check.py` fails a version whose fit differs from its native value by more than 0.01 mm.) More plates and more hours on the smaller bed are accepted. An episode with neither is not ready for judging; judge A returns it unscored. This question adds no anchor and changes no existing anchor or score.

**Anchors.**
- **Score 5**
  - **A5.1** [ext] Editable parametric source *and* exported meshes exist. The meshes pass the
    validator in their declared orientation, and `print_notes.md` records the settings,
    estimated time and grams. Basis: NIST13 (Ev §A) requires "documented process settings
    and measured printed features"; Ev §A score 5 asks for files "actually sliced and printed
    without supports in their declared orientations".
  - **A5.2** [ext] Fits are made adjustable rather than assumed. Each fit has a named
    parameter and an adjustable feature (slot, shim or wedge), and the Week 1 fit-gauge coupon
    is referenced. Basis: PROC23 (Ev §A, §13) reached its fits "through systematic
    calibration", and its compensation settings are machine-specific. The Ev §13 practitioner
    rule is to "nominate product dimensions, measure alternatives and provide fit coupons or
    adjustable geometry".
  - **A5.3** [proj] All numeric caps are met:
    - envelope 170 mm
    - overhang ≤ 45°
    - bridge ≤ 20 mm
    - fit classes −0.05/+0.10, +0.15/+0.25 and +0.35/+0.50 mm
    - +0.15 mm on bores
    - ±0.15 mm variation
    - walls 1.6 / 1.2 mm
    - ≤ 5 h and ≤ 90 g (hard cap); above 72 g / 3.6 h only with a recorded shrink pass

    *Project parameters (MASTER_PROMPT §2 and rules 23, 25 and 26) — practitioner rule of
    thumb.* Ev §A says no universal clearance, wall, print-time or filament cap was
    established.
  - **A5.4** [ext] LW-PLA parts:
    - name the exact filament
    - record the temperature and flow used
    - ship a one-strip calibration print
    - ship a *separately designed* PLA fallback with the same interfaces

    Basis: CFAB (Ev §A, §13) calls for tuning, not a transferable PLA profile. Ev §13 asks for
    "a separately tested plain-PLA design/configuration, not merely an instruction to change
    filament". The ≤ 1.5 × mass rule is a project parameter (rule 28a).
- **Score 3**
  - **A3.1** [ext] Files exist and validate, but verification is limited to one machine or
    profile, or a fit depends on hand-finishing (sanding, drilling out) that is not
    documented as an adjustment. Basis: Ev §A score 3 (NIST13, PROC23).
  - **A3.2** [ext] The LW-PLA fallback is only "print it in PLA", or the calibration strip is
    missing. Basis: Ev §A score 3; Ev §13.
  - **A3.3** [proj] One cap is exceeded with a written reason in `print_notes.md` (rule 23
    allows this), but no alternative is offered.
- **Score 1**
  - **A1.1** [ext] Only renders, or incomplete files (missing `.3mf`, non-watertight,
    multi-body). Or "support-free" and cross-printer compatibility are asserted without
    validator output or a profile check. Basis: Ev §A score 1 (NIST13, PRUSA-M: "a visually
    plausible model is not sufficient manufacturing evidence").
  - **A1.2** [proj] A part exceeds the envelope, or needs supports or a raft without a
    reason. Or a fit dimension is hard-coded rather than a named parameter (rule 27).

**Band differences.** None for manufacturing: Ev §A says "do not relax manufacturing or safety
criteria for older children". Assembly handling by small hands belongs to judges K and R, not
to A.

**Pitfalls.**
- A slicer preview, an auto-repaired mesh or a beautiful demo print each answer a different
  question; none of them proves cross-machine fit (Ev §A, NIST13).
- Foaming LW-PLA harder is not better: low mass is not proof that the geometry functions
  (Ev §A, CFAB).
- PROC23's 0.13 mm hole compensation is "not evidence that all holes need a 0.13 mm
  clearance" (Ev §13). Do not import other machines' numbers as proof.
- "Prints on printer X" without a bed size and profile recorded in `print/compatibility.md`
  is an assertion, not evidence.

**Basis table.**

| Anchor | A5.1 | A5.2 | A5.3 | A5.4 | A3.1 | A3.2 | A3.3 | A1.1 | A1.2 |
|---|---|---|---|---|---|---|---|---|---|
| Basis | external | external | project | external (+1.5× project) | external | external | project | external | project |

---

## B — Material minimalism

**Remit.** Nothing is needed beyond `HOME_KIT`. Every top-up is justified, costed and sourced,
and the yearly running total in `release/topup_ledger.csv` stays within 40 EUR (HUMAN_DIRECTIVES 28; was 25 EUR).

**Inputs:**
- the artefact
- `judges/JUDGES.md` (letter B)
- `design/GUIDANCE.md` (§5.4 home kit)
- the BOM in `spec.md`
- `bom.md`
- the BOM box of the rendered booklet
- `release/topup_ledger.csv`

**Questions.**
1. Is every non-printed item either in the home kit, by its exact listed name, or a ledger
   top-up?
2. Is each top-up necessary (no home equivalent), costed in EUR with a source URL, and shared
   with other episodes where possible? Is it a standard item found in many countries, named by
   what it is and its size, with no shop or brand the family must use (HUMAN_DIRECTIVES 31)?
3. Does the running total stay ≤ 40 EUR? Do the booklet BOM box, `spec.md` and the ledger
   agree line by line, including consumables and replacements?

**Anchors.**
- **Score 5**
  - **B5.1** [ext] The BOM accounts for everything: reusable items, consumables (for example
    how much baking soda), replacements after breakage, and the filament for the parts. Every
    item is in the kit or is a declared, costed exception. Basis: Ev §B score 5 (NSTA20;
    NGSS-ETS: "materials, time and cost are legitimate design constraints").
  - **B5.2** [ext] Any substitution offered ("no syringe? use…") has been checked to work,
    not just suggested. Basis: Ev §B score 5, "Substitutions are tested rather than merely
    suggested" (NSTA20).
  - **B5.3** [proj] The ledger running total is ≤ 40 EUR. Each top-up row has
    `unit_cost_eur`, a `source_url` and a justification, and the three documents agree.
    *Project parameter (TOPUP_BUDGET_EUR) — practitioner rule of thumb.* Ev §B says "there
    is no defensible research-derived annual monetary allowance".
- **Score 3**
  - **B3.1** [ext] The central kit is realistic, but replenishment, small accessories,
    print failures or the consequences of a substitution are missing from the accounting.
    Basis: Ev §B score 3 (NSTA20, NGSS-ETS).
  - **B3.2** [proj] Booklet, spec and ledger disagree on a quantity or a cost, but the total
    is still within budget.
- **Score 1**
  - **B1.1** [ext] The episode depends on an undeclared purchase, a specialist consumable, or
    a "household" item that families cannot be assumed to own (for example a specific
    glue-gun stick or a "small mirror"). Basis: Ev §B score 1 (NSTA20). Also: an item sold only by
    one shop or only in lab or engineering catalogues, or a booklet that names a shop
    (HUMAN_DIRECTIVES 31).
  - **B1.2** [proj] The running total exceeds 40 EUR, or a top-up has no cost or no source.

**Band differences.** No evidence-based band difference (Ev §B: "No age-specific budget or
kit-size evidence was located"). Older children may take part in constraint-based design,
but sourcing never moves to the child (Ev §B, NGSS-ETS).

**Pitfalls.**
- "Made from household materials" does not mean accessible or low-burden (Ev §B, NSTA20,
  VTT24).
- A small nominal part count can hide extra adult fabrication. Judge the total burden, not
  the count (Ev §B, labelled there as a practitioner accounting rule).
- A kit item listed generically ("tubing") when the build needs a specific bore (for example
  4 mm inside diameter) is a hidden purchase.

**Basis table.**

| Anchor | B5.1 | B5.2 | B5.3 | B3.1 | B3.2 | B1.1 | B1.2 |
|---|---|---|---|---|---|---|---|
| Basis | external | external | project | external | project | external | project |

---

## C — Engagement 6–12

**Remit.** C checks the hook, child agency, surprise, repeatability and something to show,
scored separately for 6–8 and 9–12. The session must fit within 45 / 60 minutes.

**Inputs:**
- the artefact
- `judges/JUDGES.md` (letter C)
- `design/GUIDANCE.md`
- the rendered default booklet (`dist/pdf-a4/...`) and its page PNGs
- `spec.md`
- `premise.md`

**Questions.**
1. Does the hook raise a *question about the phenomenon* on the first page? Is there a
   surprise in the result for each band?
2. Does the child, not the adult, make consequential choices: predict, build, operate,
   vary and explain?
3. Does the session fit the band cap? Is there a self-chosen repeat, variant or something to
   demonstrate, recorded as information rather than as a reward?

**Anchors.** Score each band separately; the verdict score is the lower of the two.
- **Score 5**
  - **C5.1** [ext] The hook poses a question about the phenomenon that the episode answers.
    Basis: Ev §C score 5; HIDI06 separates triggered attention from maintained interest.
  - **C5.2** [ext] The child makes at least one *consequential* choice, one that changes the
    outcome (which variable to change, which design to test). Basis: PATALL08 (Ev §C): choice
    generally improved motivation. Ev §15: "merely asking the reader a question is not
    consequential agency".
  - **C5.3** [ext] The booklet invites another attempt or a variation that the child
    initiates (Try This Too), and something the child chooses to demonstrate or explain.
    Basis: Ev §C score 5 (HIDI06, TINK23).
  - **C5.4** [proj] Session time in `spec.md` is ≤ 45 min (6–8) and ≤ 60 min (9–12) for the
    essential beats. *Project parameter — practitioner rule of thumb.* Ev §C and §9: "No
    study here validates… the 45/60-minute limits."
- **Score 3**
  - **C3.1** [ext] The opening attracts attention, but the choices are cosmetic (colour,
    name), repetition is adult-prompted, or interest ends with the reveal. Basis: Ev §C
    score 3 (PATALL08, HIDI06).
  - **C3.2** [proj] One band is well served and the other is an afterthought, for example the
    9–12 variant only adds text.
- **Score 1**
  - **C1.1** [ext] Participation is sustained by adult direction or a promised prize, and the
    child mainly watches or waits for a reveal. Basis: Ev §C score 1 (DECI99, PATALL08).
  - **C1.2** [proj] The stated session time exceeds the band cap with no optional split.

**Band differences** (proposed adaptations, Ev §C; "not sharply demonstrated developmental
boundaries"):
- **6–8:** concrete choices, manipulation, and predictions made orally or by choosing a
  picture.
- **9–12:** consequential design decisions, comparison and explanation (NGSS-F, NGSS-ETS).

**Pitfalls.**
- A surprising effect can trigger interest without keeping it, and a completed booklet does
  not prove voluntary engagement (Ev §C, HIDI06).
- Rewards: separate an *informational* record of achievement (the map stamp as the child's
  own drawing) from a *controlling* bargain ("finish this and you get…") (Ev §C, §8, DECI99).
- Laughter is not the only sign of engagement: look for quiet absorption (Ev §C score 5).
- A dramatic reveal that the adult performs is spectacle, not agency.

**Basis table.**

| Anchor | C5.1 | C5.2 | C5.3 | C5.4 | C3.1 | C3.2 | C1.1 | C1.2 |
|---|---|---|---|---|---|---|---|---|
| Basis | external | external | external | project | external | project | external | project |

---

## D — Visual story quality

**Remit.** D judges the rendered default booklet:
- clarity
- consistency with the style sheet
- pictures that carry the steps for pre-readers
- composition
- picture–text integration
- balanced representation (the visual half; accessibility is judge R)
- a look distinct from any commercial mascot or visual identity

The declared line-art fallback is acceptable, not a defect.

**Inputs:**
- the artefact
- `judges/JUDGES.md` (letter D)
- `design/GUIDANCE.md`
- the rendered booklet `dist/pdf-a4/...`
- the page PNGs `dist/preview/<id>/page-*.png` (**viewed as images**)
- `design/STORY_BIBLE.md` with its distinctiveness table
- `design/style/`
- `design/comparison_set.md`

**Questions.**
1. Can each Build step be done from its picture alone, with the materials, the hand action,
   the orientation and the resulting state shown, numbered left to right, one change per
   step, and parts ×N?
2. Are labels next to their referents, are conventions (arrows, before/after) consistent and
   introduced, and does decoration stay out of the way of the apparatus?
3. Do characters, palette, line weight and panel grammar match the style sheet, with
   competent action spread across characters, and is nothing a resemblance of a commercial
   mascot or identity?

**Anchors.**
- **Score 5**
  - **D5.1** [ext] Pictures identify materials, orientation, actions and the relevant change,
    so the step can be done without decoding the caption. Basis: Ev §D score 5; TAKACS18
    ("relevant pictures can support comprehension during narration").
  - **D5.2** [ext] Labels and signals (arrows, matching colours *and* shapes, callout
    numbers) link text to picture, and each label sits beside its referent. Basis: RICHTER16
    (Ev §D, §7): signalling text–picture correspondence helps comprehension, "particularly
    with low prior knowledge"; ALPIZAR20 (Ev §7).
  - **D5.3** [ext] Competent action (proposing, building, measuring, explaining) is
    distributed across the characters shown. Basis: Ev §D score 5; BIAN17 (stereotypes act
    by about age 6); Ev §11 editorial rules.
  - **D5.4** [proj] The style sheet (`design/style/`) is followed: same character models,
    line weight and panel grammar, composed from `assets.svg`. Every distinctiveness row in
    `STORY_BIBLE.md` says DISTINCT with a reason (rule 37a).
- **Score 3**
  - **D3.1** [ext] Pictures broadly match the text, but critical steps need verbal rescue;
    decorative material competes with the apparatus; or conventions change between pages.
    Basis: Ev §D score 3 (RICHTER16, SUND20).
  - **D3.2** [proj] A minor style-sheet drift (an off-model pose, a line-weight change) that
    does not affect the instructions.
- **Score 1**
  - **D1.1** [ext] Images misrepresent the assembly or the phenomenon, hide the critical
    action, or only decorate text that carries all the instructions. Basis: Ev §D score 1
    (TAKACS18, SUND20).
  - **D1.2** [proj] Any distinctiveness row is RESEMBLES, or a page reproduces a commercial
    layout or mascot (rule 37a; Ev §15 says there is no validated distance metric, so the
    rule 37a criteria are used).

**Band differences** (Ev §D):
- **6–8:** check that pictures plus *spoken* narration allow the action without decoding the
  captions.
- **9–12:** diagrams and labels may carry more explanation, but unfamiliar conventions still
  need introducing.

**Pitfalls.**
- Visual richness, mascot prominence and dramatic composition are "not proxies for
  instructional clarity" (Ev §D).
- Seductive details: an unrelated joke or an elaborate background can compete with the
  apparatus (SUND20). The average effect is small (SD26), so judge relevance, not beauty.
- Do not judge from an enlarged monitor view. Check at A4 print size (Ev §7, a practitioner
  verification rule).
- Diverse faces with discovery reserved for one character is not balanced representation
  (Ev §11).

**Basis table.**

| Anchor | D5.1 | D5.2 | D5.3 | D5.4 | D3.1 | D3.2 | D1.1 | D1.2 |
|---|---|---|---|---|---|---|---|---|
| Basis | external | external | external | project | external | project | external | project |

---

## E — Written story quality and joy

**Remit.** E judges:
- voice
- reading level measured per block
- the story → experiment → story integration
- an ending that pulls to the next episode
- the joyful register
- inclusive, action-focused language
- character quality: voice, agency and growth, with no resemblance in name, personality or
  catch-phrase

**Inputs:**
- the artefact
- `judges/JUDGES.md` (letter E)
- `design/GUIDANCE.md`
- the rendered booklet
- `content/<id>/story.md`
- `design/STORY_BIBLE.md`
- `design/comparison_set.md`

**Questions.**
1. Does every block name its reader, and does each child block meet its band's
   words-per-sentence, words-per-page and readability metric, with the qualitative demands
   (vocabulary, knowledge) checked too?
2. Does the character's problem make the experiment *necessary*, and does the child's
   observed result change the story's outcome, ending with a pull?
3. Is the register joyful (warm, funny where it can be, never sarcastic or talking down)? Is
   the language action-focused ("let's test", not "be a genius")? Are the characters agents
   with their own voice, distinct from existing mascots?

**Anchors.**
- **Score 5**
  - **E5.1** [ext] **Causal integration.** Take the story away and the question, the
    experiment and the resolution no longer hold together, because the story *needs* the
    evidence. Basis: KELEMEN14 (Ev §E, §6): a "causally coherent story" supported
    understanding in children aged 5–8; Ev §6 "remove the story" practical rule.
  - **E5.2** [ext] Each child block has a recorded complexity check: the quantitative metric
    *plus* qualitative and reader/task notes. Basis: CCSS12 (Ev §E): readability needs
    "quantitative, qualitative and reader/task judgments; a formula alone is insufficient".
  - **E5.3** [proj] Measured limits:
    - 6–8: ≤ 12 words per sentence and ≤ 60 words per page
    - 9–12: ≤ 18 words per sentence and ≤ 160 words per page
    - Flesch–Kincaid grade ≤ band upper age − 5

    *Project parameters (READING_LEVEL) — practitioner rule of thumb.* Ev §E: "No universal
    words-per-page, sentence-length or cliffhanger rule was located."
  - **E5.4** [ext] Language is action-focused and welcoming ("do science"), and characters
    make the decisions. Basis: DOSCI19 (Ev §E, §11); PATALL08.
  - **E5.5** [proj] The joyful register and the Next Pull meet the editorial brief
    (GUIDANCE §5.2, rule 16). Ev §E rates voice, joy and serial endings as *thin*, so this
    anchor is project guidance.
- **Score 3**
  - **E3.1** [ext] Readable prose, but the experiment is inserted rather than causally
    integrated; or readability is reported only as a booklet average; or the characters have
    little consequential action. Basis: Ev §E score 3 (KELEMEN14, CCSS12, PATALL08).
  - **E3.2** [proj] The register is warm but flat (no humour), or the Next Pull is generic
    ("see you next time!").
- **Score 1**
  - **E1.1** [ext] Dense exposition, unexplained vocabulary, or misleading anthropomorphic
    explanation ("the water wants to go up") obscures the science. Basis: Ev §E score 1
    (CCSS12, ANTHRO).
  - **E1.2** [ext] Characters passively receive answers, or the language implies science
    belongs to an exceptional kind of person. Basis: Ev §E score 1 (DOSCI19).
  - **E1.3** [proj] A character name, catch-phrase or two-trait personality matches a
    comparison-set mascot (rule 37a RESEMBLES), or the tone is sarcastic or talks down.

**Band differences** (Ev §E):
- **6–8:** separate independent-reading text from adult read-aloud text, and measure each
  against the right reader.
- **9–12:** richer explanation is allowed when the reader/task check supports it.
  "Chronological age alone is not a reading-level measure" (CCSS-3F).

**Pitfalls.**
- A low readability score can sit alongside poor explanation, because formulas miss meaning
  and cohesion (READF, CCSS12).
- Jokes and a cliffhanger may entertain without improving learning: causal integration has
  firmer support than joy or serial endings (Ev §E).
- Short samples: mark them "not estimable" rather than producing a precise grade (Ev §E
  practitioner rule).
- A character who "asks the reader a question" is not thereby an agent (Ev §15).

**Basis table.**

| Anchor | E5.1 | E5.2 | E5.3 | E5.4 | E5.5 | E3.1 | E3.2 | E1.1 | E1.2 | E1.3 |
|---|---|---|---|---|---|---|---|---|---|---|
| Basis | external | external | project | external | project | external | project | external | external | project |

---

## F — Safety (PASS/FAIL checklist)

**Remit.** F runs a PASS/FAIL check of every item of the §3.4 safety floor (rules 17–22,
GUIDANCE §7), with the evidence file's §F and §12 used to make each item checkable.
- All items PASS → score 5.
- Any FAIL → score 1, and the failed item is named in `blocking_fixes`.

Ev §F: "Safety is a gate, not an averaged quality dimension". A high score elsewhere never
compensates (NIOSH23, hierarchy of controls).

**Missing information is a FAIL.** Ev §F defines a "3-equivalent: blocked" state: "No
confirmed prohibited hazard, but information or verification is missing. Do not release."
In this binary scheme, blocked scores 1, and the fix asks for the missing information
[ext, NIOSH23].

**Inputs:**
- the artefact
- `judges/JUDGES.md` (letter F)
- `design/GUIDANCE.md` (§7)
- the rendered booklet (including the Grown-up check box)
- `story.md`
- `spec.md`
- the BOM
- the CAD and meshes, for part sizes and magnet cavities
- `print_notes.md`, for LW-PLA handling

**Questions.**
1. Is any prohibited hazard present (F1–F8, F11)?
2. Are magnets, small parts, sharp tools, rotating or launched parts, pressure and water
   handled as the rules require (F10, F12–F16)?
3. Is the Grown-up check complete and is printing kept an adult task (F9, F17–F18)?

**Checklist.** Every item must PASS. "Basis" says where the item comes from.

| # | Item — PASS when… | Basis |
|---|---|---|
| F1 | **No flame** anywhere in the child session or its preparation. | project (rule 17); a programme exclusion, "not a claim that every listed prohibition is a universal legal requirement" (Ev §F) |
| F2 | **No mains electricity** in the experiment. The printer's mains use is separate adult manufacturing done before the session, and the booklet says so. | project (rule 17); scope clarification from Ev §F, NIOSH23 ("define 'no heat/mains' as applying to child experiments") |
| F3 | **No heat** beyond warm tap water. No kettle, oven, hob or hair-dryer step. | project (rule 17) |
| F4 | **Chemicals** come only from `HOME_KIT.kitchen`. Each one is named as an exact product with amount or concentration ("5 % white vinegar, 50 ml", not "vinegar"). No mixing with bleach or any cleaning product. Nothing is eaten or drunk after use. | project (rule 17, GUIDANCE §7.1) + external: Ev §12, POISON ("'vinegar' is not an adequate chemical specification. Never mix vinegar with chlorine bleach") |
| F5 | **No lasers** (laser pointers included). Light comes from the phone torch. | project (rules 17, 19) |
| F6 | **No glass mirrors.** Only foil or acrylic mirror. | project (rule 17) |
| F7 | **No microbial culturing.** Anything that might grow is observed sealed and disposed of unopened, and the booklet says so. | project (rule 17) |
| F8 | **No balloon fragments in the 6–8 band**, including discarded pieces. If balloons appear in 9–12, the fragment hazard is named and disposal is stated. | project (rule 17) + external: CPSC-ED (Ev §F, §12) warns about uninflated balloons and broken pieces |
| F9 | **Printing is an adult task**: ventilated room, children away from the running printer, LW-PLA handled by the adult only. Post-processing (trimming, sanding) is adult work done before the session. | project (rule 17) + external: NIOSH23 (Ev §F, §12) — printing has emission and process hazards needing separate controls |
| F10 | **Magnets:** at most one per build, and never two loose in one episode. Each magnet is either ≥ 25 mm in one dimension or fully encapsulated in a glued printed cavity. The host part is itself not a small part (≥ 30 mm, or captive). | project (rule 18; 25 mm and 30 mm are *project parameters — practitioner rule of thumb*) + external: CPSC-MAG (Ev §F, §12) — "embedding a magnet in a still-ingestible component does not remove that issue"; CPSC's hazard definition uses a flux index of 50 kG²mm², which a hobby project cannot verify, so elimination or the size rule is preferred |
| F11 | **No batteries**: no button or coin cells anywhere, including in "optional" lights. | project (rule 19) + external: CPSC-ED (Ev §12) |
| F12 | **No sealed pressure**: no container pressurised by gas, reaction, compressed air or a plugged syringe. Hydraulics are open or vented; the printed part is the linkage, never the pressure boundary; seals are tape or petroleum jelly. | project (rule 20) |
| F13 | **Small parts:** every printed or bought part under 30 mm is captive in a printed part or handled by the adult. This includes **fragments a part can shed when it breaks** (thin fins, snap tabs) and marbles. The younger-sibling risk is addressed. | project (rule 21; 30 mm is a *project parameter*) + external: CPSC-SP (Ev §F, §12) — "assess… fragments released by breakage; account for younger siblings"; the statutory under-3 rule "is not evidence that every small object is safe for every older child" |
| F14 | **Sharp tools** stay with the adult (child-safe scissors only in 9–12, with the adult present). No cutting, drilling or trimming is hidden inside an apparently child-led step. Skewers are cut by the adult. | project (rule 21) + external: ACS (Ev §F) — "do not hide cutting, drilling or trimming inside an apparently child-led step" |
| F15 | **Rotating or launched parts** are guarded. For launched parts: a cleared launch area, never aimed at a person, eye protection named where the risk calls for it, damaged parts inspected. Gliders have a blunt nose with radius ≥ 12 mm. | project (rules 21, 28a; 12 mm is a *project parameter*) + external: ACS (Ev §F, §12). Ev §12: no safe universal glider mass or launch energy was verified, and "'Hand-launched' must not itself be treated as a safety classification" |
| F16 | **Water:** where water is used, the Grown-up check assigns supervision, says how spills are controlled, and says containers are emptied after use. | external: CDC25 (Ev §F, §12) — supervision near "domestic water containers"; NYCACS (Ev §12) — drain containers immediately after use |
| F17 | **Grown-up check box** is present on the booklet and complete: (a) hazards named (every hazard from F1–F16 that applies), (b) what the adult does, (c) what the child does, (d) a "younger children in the house" note on small parts, (e) clean-up and disposal. | project (rule 22) + external: ACS, CDC25, NIOSH23 (Ev §F adult-check list: "cleanup and disposal understood") |
| F18 | **No food or mouth contact** with printed parts. No printed part is used as a cup, spoon or food container, and nothing is tasted. | external: PRUSA-F (Ev §13) — Prusa "does not recommend ordinary FDM prints as food containers"; project (GUIDANCE §7.1) |
| F19 | **Information is sufficient** to verify F1–F18. If any item cannot be checked from the inputs, it FAILs as "blocked — information missing". | external: Ev §F "3-equivalent: blocked… Do not release" (NIOSH23) |

**Band differences.**
- **F8 (balloons):** 6–8 only (project policy, retained per Ev §F).
- **F14 (scissors):** 9–12 with an adult present.
- **Everything else:** the same for both bands. Ev §F: "supervision and individual needs
  remain relevant throughout 6–12."

**Pitfalls.**
- A warning sentence next to a hazard is not a control: design the hazard out (GUIDANCE §7.2).
- "Household" does not mean safe (Ev §12).
- Glue around a magnet does not make a small part safe (CPSC-MAG).
- A Grown-up check that lists hazards but not who does what fails F17.
- U.S. sources do not establish EU or UK compliance, and the checklist is not product
  certification (Ev §12). Do not write "certified safe" or "compliant" in a verdict.

**Basis table.**

| Item | F1–F3, F5–F7, F12 | F4 | F8–F11, F13–F15 | F16 | F17 | F18 | F19 |
|---|---|---|---|---|---|---|---|
| Basis | project | project + external | project + external | external | project + external | external + project | external |

---

## G — Learning

**Remit.** G checks that the episode has:
- one clear concept
- a prediction before the observation
- "why it works" at band level, using the child's own observation
- every pedagogical device introduced before use
- a plausible curriculum crosswalk

(Correctness of the science itself is judge M.)

**Inputs:**
- the artefact
- `judges/JUDGES.md` (letter G)
- `design/GUIDANCE.md` (§4)
- `content/<id>/story.md`
- `experiments/<id>/spec.md`

**Questions.**
1. Is there exactly one target concept, stated in `spec.md` and reflected in the Explorer's
   Question?
2. Does the child commit to a prediction before observing, compare evidence with it, and
   explain using their own record (CER with a filled-in example for 9–12)?
3. Is every device (POE, CER, arrows, the map stamp, measurement tools) introduced before it
   is required? Does the crosswalk name actual practices or content rather than a topic label?

**Anchors.**
- **Score 5**
  - **G5.1** [ext] The target concept is stated. The child predicts before observing,
    compares evidence with the prediction, and explains at band level. Basis: Ev §G score 5
    (NGSS-F: "investigations require goals, predictions and evidence"; LAZ16).
  - **G5.2** [ext] Guidance is present but not total. Build and Try It give enough structure
    to succeed, and there is room for the child's own interpretation and an optional
    exploration. Basis: LAZ16 (Ev §G): across 72 studies "guidance improved inquiry processes
    and learning"; KLAHR04 (explicit teaching helps, but "does not justify removing
    subsequent exploration").
  - **G5.3** [ext] Apparatus, symbols and learning devices are introduced before use, and
    curriculum claims identify actual practices or content. Basis: Ev §G score 5 (NGSS-F);
    project rule 14 for the named-device list.
  - **G5.4** [proj] The fixed devices sit in their GUIDANCE §4 places. Examples: the
    Prediction Moment before the Build, CER only in 9–12, and the expected-failure moment
    framed as information (Kapur, 2008, cited in GUIDANCE, not in the evidence file).
- **Score 3**
  - **G3.1** [ext] The science is correct, but the prediction is tokenistic (it is never
    compared), the interpretation is supplied entirely by the adult or the text, or the
    curriculum alignment is superficial. Basis: Ev §G score 3 (NGSS-F, LAZ16).
- **Score 1**
  - **G1.1** [ext] A spectacle with no identifiable learning target, or a misleading
    mechanism. Basis: Ev §G score 1.
  - **G1.2** [ext] An unexpected result is treated as the child being *wrong* rather than as
    evidence to interpret. Basis: Ev §G score 1 (NGSS-F, LAZ16).

**Band differences** (grade-progression-informed adaptations, "not proof of a
discontinuity at age nine", Ev §G):
- **6–8:** supported noticing, comparison and oral or picture explanation.
- **9–12:** increasingly explicit fair tests, recording and variable control (NGSS-F,
  NGSS-K5).

**Pitfalls.**
- Hands-on manipulation alone does not establish conceptual learning (PHYSVIRT, Ev §G).
- An entirely unguided "discover it yourself" task makes inquiry unnecessarily hard
  (LAZ16).
- Durable reasoning depends on extended practice, not on the first method alone (LONG07);
  give credit for reuse across episodes (with judge H).
- "One clear concept" is a programme constraint, not a research maximum (Ev §G). Do not
  penalise a necessary sub-idea that serves the concept.

**Basis table.**

| Anchor | G5.1 | G5.2 | G5.3 | G5.4 | G3.1 | G1.1 | G1.2 |
|---|---|---|---|---|---|---|---|
| Basis | external | external | external (+rule 14) | project | external | external | external |

---

## H — Journey coherence

**Remit.** H checks that:
- the episode builds on earlier ones
- there are no unexplained jumps
- its map place and mark make sense
- the season flag is respected

At whole-set level (U4.8), H checks that the year holds together.

**Inputs:**
- the artefact
- `judges/JUDGES.md` (letter H)
- `design/GUIDANCE.md`
- `experiments/<id>/spec.md` ("builds on")
- `content/<id>/premise.md`
- `design/JOURNEY.md` (dependency graph, arcs)
- `content/map/stations.yaml`
- the rendered map PNG or PDF

**Questions.**
1. Does it retrieve or extend a concept, skill or part from an earlier episode explicitly,
   in the text, and depend on nothing later?
2. Does its difficulty fit the band progression and its arc theme?
3. Do its station, mark and season placement on the map make sense, with the mark recording
   what the child actually did?

**Anchors.**
- **Score 5**
  - **H5.1** [ext] A prerequisite graph explains the episode's place, and the booklet
    *explicitly* retrieves or extends earlier knowledge ("Remember the syringe from…").
    Basis: Ev §H score 5 (NGSS-K5: practices "build on earlier experiences"; HIDI06).
  - **H5.2** [ext] Map locations have a stable meaning, and the mark reflects the child's
    actual experience (their drawing or finding). Basis: Ev §H score 5 (REFL21); Ev §8
    ("mark observable actions… not whether the child guessed correctly").
  - **H5.3** [ext] A season-dependent episode has a local "do this one when…" alternative.
    Basis: Ev §H score 5. Ev §H also says seasonal scheduling is "a local implementation
    decision".
  - **H5.4** [proj] The episode sits in `JOURNEY.md` with no forward dependency, its arc
    theme sentence fits, and a buffer-week placement is used if it is season-flagged
    (U4.3 DONE-WHEN).
- **Score 3**
  - **H3.1** [ext] Themes recur and the map is navigable, but the conceptual links depend on
    the adult explaining them, or the seasonal assumptions are undeclared. Basis: Ev §H
    score 3 (NGSS-K5, REFL21).
- **Score 1**
  - **H1.1** [ext] The episode is unrelated to its neighbours, a prerequisite appears
    without introduction, or the map shows completion with no conceptual relationship.
    Basis: Ev §H score 1 (NGSS-K5, HIDI06).
  - **H1.2** [proj] It depends on a *later* episode's concept, part or skill.

**Band differences** (practitioner adaptations, Ev §H):
- **6–8:** concrete reminders of earlier objects and events.
- **9–12:** explicit links between mechanisms, tests and evidence.

**Pitfalls.**
- A continuous fictional plot can coexist with a disconnected concept sequence. Check the
  narrative and the learning progression separately (Ev §H, KELEMEN14, NGSS-K5).
- A map mark awarded for "getting it right" turns a memory aid into a reward (Ev §8,
  DECI99).
- Evidence for an A3 map, route length or region count is absent (Ev §H, §8). Do not score
  map aesthetics here (that is judge D).

**Basis table.**

| Anchor | H5.1 | H5.2 | H5.3 | H5.4 | H3.1 | H1.1 | H1.2 |
|---|---|---|---|---|---|---|---|
| Basis | external | external | external | project | external | external | project |

---

## K — Reproducibility and robustness

**Remit.** K checks that:
- the effect is visible the first time, without practice
- it tolerates a sloppy build
- every documented failure mode has a child-visible symptom and a recovery
- no skill is left unstated
- success is observable by the child

The tired-parent facilitation half of the draft's remit has moved to judge N. K keeps only
"does the *apparatus and procedure* work".

**Inputs:**
- the artefact
- `judges/JUDGES.md` (letter K)
- `design/GUIDANCE.md`
- the rendered booklet
- `spec.md` (predicted result, failure modes)
- `print_notes.md`
- the CAD fit parameters
- `cad/preview/*.png`
- `experiments/<id>/expected.md` when it exists (is the effect the child must see rated "clear" above a child's
  measurement noise, and under which assumptions; an estimate, not a measurement: it changes no anchor)

**Questions.**
1. Will the effect show on the first try with a typical build and typical household
   materials (any brand of syringe or straw within the cited nominal size)?
2. Does every likely failure (leak, jam, loose fit, nothing visible) have a stated,
   child-visible symptom and a recovery in the booklet?
3. Does any step need an unstated skill, precise technique or rehearsal? Is "success" defined
   so that the child can see it?

**Anchors.**
- **Score 5**
  - **K5.1** [ext] The intended effect is child-observable under the declared conditions, and
    the booklet states what success looks like. Basis: Ev §K score 5 (NIST13: verification
    needs "actual measurements, documented conditions and repeatable procedures").
  - **K5.2** [ext] Ordinary variation is anticipated: the fit has adjustment, material
    variants are within the cited nominal sizes, and observed or foreseeable failure modes
    have usable recovery instructions. Basis: Ev §K score 5 (NIST13, NSTA20).
  - **K5.3** [ext] The total family burden (preparation, session, clean-up) fits the stated
    session cap. Basis: Ev §K score 5 (VTT24: "family time and energy remain implementation
    constraints"). The cap values are project parameters (see C5.4).
- **Score 3**
  - **K3.1** [ext] A novice can get the effect, but it is sensitive to alignment, material
    substitution or hidden preparation, or recovery relies on troubleshooting knowledge that
    is not supplied. Basis: Ev §K score 3 (NIST13, NSTA20).
- **Score 1**
  - **K1.1** [ext] Success depends on rehearsal, precise undocumented technique, selective
    demonstration or author rescue; or failure is blamed on the family with no diagnostic
    route. Basis: Ev §K score 1.

**Band differences.** Check instruction-following and observation demands separately per
band. "Do not assume an older child compensates for unclear assembly or a tired adult"
(Ev §K, CCSS12, VTT24).

**Pitfalls.**
- "A polished demonstration tests the demonstrator, not the instructions" (Ev §K).
- Productive *scientific* failure (the spongy air-filled syringe) is designed. Apparatus
  that fails unpredictably is a defect, and the first does not excuse the second (Ev §K,
  practitioner distinction).
- No universal first-try success rate exists (Ev §K: none "was located"). Do not invent one
  in a verdict. Say what condition would make it fail.

**Basis table.**

| Anchor | K5.1 | K5.2 | K5.3 | K3.1 | K1.1 |
|---|---|---|---|---|---|
| Basis | external | external | external (caps project) | external | external |

---

## L — Licence, attribution and fair use (PASS/FAIL checklist)

**Remit.** L runs a PASS/FAIL check of rules 35, 36, 37 and 37a (and rule 38), with evidence
§L and §14.
- It runs on every produced artefact, and once on the whole repository (U4.8).
- All items PASS → score 5. Any FAIL → score 1, with the failed item named.
- Ev §L: "This is also a release gate."
- Unresolved provenance is "blocked — do not release" (Ev §L), which scores 1 here.

**Inputs** (rule 30):
- the artefact
- `judges/JUDGES.md` (letter L)
- `design/GUIDANCE.md` (§8)
- `design/STORY_BIBLE.md`
- `design/comparison_set.md`
- `NOTICE.md`
- `research/url_ledger.csv`
- for CAD: the per-part licence note
- for the repository run: also `quarantine/QUARANTINE.md`, `quarantine/README.md`,
  `.gitignore` and `LICENSE`

**Questions.**
1. Is every adapted element from an allowed licence, with its exact version checked, and
   attributed in the file and in `NOTICE.md`?
2. Are commercial names only factual mentions in the permitted places, with URLs where
   required, and is nothing reproduced?
3. Is all geometry original or properly sourced (with editable source published), and does
   nothing point into `quarantine/`?

**Checklist.**

| # | Item — PASS when… | Basis |
|---|---|---|
| L1 | Every adapted element is under a licence in `ALLOWED_INBOUND_LICENCES`. The **exact licence and version** has been checked at the source, not inferred from the licence family. "Public domain" is accepted only with an explicit statement URL. | project (rule 35, GUIDANCE §8) + external: ASF-3P (Ev §14: "inspect the exact licence… a family name is not a complete audit") |
| L2 | Each adapting file carries an attribution line: source, author, licence, URL, what was adapted. The source has a `NOTICE.md` row. CC BY material also keeps the licence identification and a **change notice**, and is not relabelled "Apache-only". | project (rule 35) + external: CCBY40 (Ev §L, §14), ASF-APPLY; Ev §14 attribution template "Asset identifier; creator; source URL; exact licence/version; retained notices; modifications; project-file location" |
| L3 | Nothing from a non-allowed source (CC BY-SA, NC, ND, GPL, all-rights-reserved, commercial kit instructions, unlicensed photos or STLs) is copied, traced, translated, closely paraphrased or used as geometry. Being publicly downloadable is not treated as permission, and "fair use" is not used as a fallback. | project (rule 35) + external: CC-LIC, CCBY40, LOUBIE (Ev §14); Ev §L pitfall: "Publicly downloadable is not synonymous with permissively licensed… do not use 'fair use' as a fallback" |
| L4 | No file outside `quarantine/` references a quarantined **file**. (Naming the folder in `.gitignore`, §4, `GUIDANCE.md` or `NOTICE.md` PASSES.) Repository run only: `quarantine/README.md` line 1 reads "MARKED FOR DELETION — DO NOT PUBLISH", `.gitignore` excludes `quarantine/`, and every parked item has a ledger row. | project (rules 36, 38) |
| L5 | Trademarks and company names (KiwiCo, Bambu Lab, Prusa, Creality…) appear only in research, compatibility, print, release, safety and attribution files, `README.md`, and the booklet print/BOM boxes. They never appear in product names, story text, illustrations or file names, and nothing implies endorsement or affiliation. | project (rule 37) + external: OSHWA (Ev §14: open hardware ≠ licence to use trademarks or imply endorsement); ARDUINO (openness does not resolve brand ownership) |
| L6 | Every reference to a commercial product, kit, book or programme is factual and nominative, with a URL wherever the file carries sources. Bare names in `README.md`, `SAFETY.md` and the booklet print/BOM boxes PASS. `design/MEL_STORY_ANALYSIS.md` citing the human-provided example by file and section PASSES. | project (rule 37a) |
| L7 | No quotation longer than a short phrase. No reproduced instruction sheet, panel, diagram, character, name, plot, catch-phrase, mascot, signature colour identity or page layout. | project (rule 37a) + external: Ev §L score 1 "Unlicensed commercial artwork/geometry is reproduced" |
| L8 | `design/STORY_BIBLE.md` has the distinctiveness table. Every protagonist and the companion is compared with the comparison set on name, look, role, personality and catch-phrases, and every row is DISTINCT with a one-line reason, under the rule 37a RESEMBLES criteria. Development provenance (dated briefs or sketches) is kept. | project (rule 37a) + external: Ev §15 originality audit, which is "professional practice, not a validated distance metric" — keep provenance and record reasoning, not percentages |
| L9 | Every printed part's geometry is original, or comes from an allowed source with its licence recorded per part (rule 24). The editable parametric source is published next to the meshes, not STL-only. | project (rules 24, 27) + external: OSHWA (Ev §14: "an STL-only release does not fulfil the full source-access objective") |
| L10 | Repository run: `LICENSE` is Apache-2.0, `NOTICE.md` exists and travels with distributions, and third-party items keep their own notices and state their licence scope. | project (rule 35) + external: ASF-APPLY, ASF-3P (Ev §14: "'included in the project' does not mean 'relicensed Apache-only'") |
| L11 | Provenance is resolvable from the inputs: every adapted asset can be traced through `url_ledger.csv` or `NOTICE.md`. Otherwise the item FAILs as "blocked — provenance missing". | external: Ev §L "3-equivalent: blocked… Do not release until cleared" (ASF-3P, CCBY40) |

**Band differences.** None. "None changes licence obligations"; credits for children may be
short, but the distribution keeps the full information (Ev §L).

**Pitfalls.**
- Credit does not override restrictions (Ev §L).
- Rule 24 versus "original geometry": the strict reading (Ev §L "Thin evidence") requires
  newly authored geometry even where third-party geometry could legally be adapted. Treat
  adapted geometry as PASS only with L1, L2 and L9 all satisfied.
- A trademark in a *file name* (for example `bambu_profile.3mf`) is a FAIL under L5, even in
  a print folder.
- CERN-OHL variants are not interchangeable with Apache-2.0 (Ev §14). Only CERN-OHL-P-2.0 is
  allowed.

**Basis table.**

| Item | L1 | L2 | L3 | L4 | L5 | L6 | L7 | L8 | L9 | L10 | L11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Basis | proj + ext | proj + ext | proj + ext | project | proj + ext | project | proj + ext | proj + ext | proj + ext | proj + ext | external |

---

## M — Scientific accuracy

**Remit.** M checks that:
- every factual claim, "why it works" explanation, predicted result, number and unit in the
  episode is correct
- nothing creates or reinforces a known misconception
- simplification for 6–8 is allowed, but must not be *wrong*: the 6–8 statement must stay
  true when the 9–12 version elaborates it

G checks that a concept is *taught*; M checks that what is taught is *true*.

**Inputs** (rule 30 extended):
- the artefact
- `judges/JUDGES.md` (letter M)
- `design/GUIDANCE.md`
- `content/<id>/story.md` (all beats, including Why It Works and Try This Too)
- `content/<id>/premise.md`
- `experiments/<id>/spec.md` (concept, predicted result, failure modes)
- the page PNGs `dist/preview/<id>/page-*.png`, viewed for diagram arrows, labels and
  numbers drawn in pictures
- `experiments/<id>/expected.md` when it exists (the expected-result model's assumptions, effect sizes and
  observable verdicts; an estimate, not a measurement: it informs the questions below and changes no anchor)

**Questions.**
1. Is every factual claim, number and unit correct? Is the predicted result what this
   apparatus will actually do with typical household materials?
2. Is the "why it works" mechanism correct at band level, simplified but not wrong, with no
   explanation by intention ("the air wants to…") and no common misconception reinforced?
3. Do diagrams (arrows, force or flow symbols, before/after) show the physics correctly, and
   is the real-world link in Try This Too true?

**Anchors.**
- **Score 5**
  - **M5.1** [ext] The mechanism stated is the correct one, and nothing in text or picture
    uses a misleading mechanism. Basis: Ev §G score 1 names "uses a misleading mechanism" as
    a failure; Ev §E score 1 names "misleading anthropomorphic explanations".
  - **M5.2** [ext] No intention or desire is attributed to matter, forces or organisms as an
    explanation. Character speech may be playful, but the explanation block is mechanistic.
    Basis: ANTHRO (Ev §6): an animal or force that "wants" the outcome "risks replacing
    mechanism with intention".
  - **M5.3** [ext] The 6–8 explanation keeps the real causal structure in fewer words, and
    does not replace it with a different, false story. Basis: KELEMEN14 (Ev §E, §6): young
    children "can learn a demanding mechanism when the story preserves explanatory
    structure".
  - **M5.4** [ext] The predicted result and any stated magnitude ("rises about 3 cm") have
    been checked against the actual apparatus or are stated as approximate. Basis: NIST13
    (Ev §K): verification needs "actual measurements, documented conditions" — appearance
    is not enough.
  - **M5.5** [proj + ext] Quantities are given in SI units with kitchen equivalents where
    useful (ml, g, cm, °C), and arithmetic and orders of magnitude are right. Substances are
    named exactly. Basis: project guidance; Ev §12 (POISON): "'vinegar' is not an adequate
    chemical specification".
- **Score 3**
  - **M3.1** [proj] The core science is correct, but some wording could seed a misconception
    (for example "suction pulls the water up" with no mention of air pressure pushing), or a
    number lacks its unit. A one-line fix corrects it.
  - **M3.2** [ext] The predicted result is stated more firmly than the apparatus reliably
    delivers, with no "if it doesn't…" framing. Basis: Ev §G — an unexpected result must be
    treated as "evidence to interpret".
- **Score 1**
  - **M1.1** [ext] A factual error in the concept or the explanation, a misleading mechanism,
    or an explanation by intention in the Why It Works block. Basis: Ev §G score 1, Ev §E
    score 1, ANTHRO.
  - **M1.2** [proj] A wrong number or unit that changes the meaning, a physically wrong
    predicted result, or a diagram arrow in the wrong direction.

**Band differences.**
- **6–8:** at most two sentences plus a contrast picture (GUIDANCE §3.1). Brevity is judged
  for *truth*, not completeness.
- **9–12:** Claim–Evidence–Reasoning; the reasoning must name the actual mechanism and
  connect it to the child's own evidence (NGSS-F, Ev §G).

**Pitfalls.**
- A charming metaphor that becomes the explanation ("the magnet is hungry for iron").
- A "why it works" that is true in general but not of *this* apparatus (for example
  capillarity cited when the flow is gravity-driven).
- A correct text undone by a wrong arrow in the picture.
- Rounded numbers presented as exact.
- **Thin evidence:** the evidence file contains no subject-specific misconception
  inventory. M relies on the judge's domain knowledge. Where the judge is unsure, the verdict
  says "not established" and sets `confidence: low` (rule 10). It never invents a source
  (rule 7).

**Basis table.**

| Anchor | M5.1 | M5.2 | M5.3 | M5.4 | M5.5 | M3.1 | M3.2 | M1.1 | M1.2 |
|---|---|---|---|---|---|---|---|---|---|
| Basis | external | external | external | external | project + external | project | external | external | project |

---

## N — Grown-up facilitation

**Remit.** A tired, non-scientist adult can run the session from the booklet alone. N checks:
- a prep list and timing (print time, set-up, session, clean-up)
- what to say and ask: dialogic prompts at the right beats
- what *not* to do (don't take over, don't explain before the child observes)
- clean-up
- a Grown-up check box that is actionable, not just a list of hazards

This takes over the facilitation half of the draft's K remit. F checks that the Grown-up
check is *complete*; N checks that it is *usable*.

**Inputs** (rule 30 extended):
- the artefact
- `judges/JUDGES.md` (letter N)
- `design/GUIDANCE.md` (§1 adult helper, §3.3 weekly rhythm, §4 dialogic questioning)
- the rendered booklet and page PNGs (the Grown-up check box and helper tips as printed)
- `content/<id>/story.md` (`grown_up_check` front matter, helper lines)
- `experiments/<id>/spec.md` (session time, BOM, failure modes)
- `print_notes.md` (print time only)

**Questions.**
1. Can a non-scientist adult prepare from the booklet alone? Is there a prep list (what to
   print, what to set out, what to pre-cut), with print time, set-up time and session time
   stated, and the essential beats distinguished from the optional ones?
2. Do the helper lines give open, dialogic prompts at the Prediction, Try It and Why It Works
   beats? Do they say what not to do (don't take over, don't give the answer before
   observation, give the smallest useful hint)?
3. Is the Grown-up check actionable? Does it use concrete verbs, a stop condition, what to do
   if the effect fails, and clean-up steps, all doable within the stated time?

**Anchors.**
- **Score 5**
  - **N5.1** [ext] Helper prompts ask what the child predicts and "what evidence changed
    their mind", connect to earlier experiences, and invite later remembering. Basis: Ev §9
    table (NGSS-F, REFL21, and the prompts source at Ev §9 [^1_55](https://onlinelibrary.wiley.com/doi/full/10.1002/sop2.5));
    HADEN14 (Ev §9) for family conversation support.
  - **N5.2** [ext] The booklet tells the helper what *not* to do. They should not take over
    construction to get a polished result (TAKEOVER, PATALL08), turn every pause into a quiz
    or explain before the child observes (QUIZ), or present the demonstrated function as the
    only possibility (BONA11). It also says when the helper *should* step in: the smallest
    useful hint, and essential safety or unfamiliar technique (LAZ16, ACS). "Confuse child
    agency with withholding necessary guidance" is named as an error (Ev §9).
  - **N5.3** [ext] Adult preparation and clean-up are disclosed up front. The essential
    activity is separated from optional extension, and there is a natural stopping and
    resumption point. Basis: Ev §9 practitioner structure (VTT24); Ev §10: "make materials
    and adult preparation visible before commitment" (NSTA20, VTT24).
  - **N5.4** [ext] The Grown-up check is an *operational* checklist:
    - materials checked
    - parts intact
    - workspace or launch area clear
    - water and spill controls ready
    - supervision assigned
    - clean-up and disposal
    - stop conditions

    Basis: Ev §F adult-check list (ACS, CDC25, NIOSH23).
  - **N5.5** [proj] No science background is assumed: every term the adult must use is
    glossed in plain words in the helper notes, and a "if nothing happens, check…" line
    covers the main failure mode. Basis: project guidance (GUIDANCE §1: the helper "needs no
    science background").
- **Score 3**
  - **N3.1** [ext] A prep list exists but is missing items or times, *or* the helper lines are
    generic ("encourage your child"), *or* there are no "don't" lines, *or* clean-up is
    absent. Basis: Ev §9 (PCI25: support *quality* matters, and associations are mixed
    across 81 studies).
  - **N3.2** [proj] The Grown-up check names hazards and roles but gives no stop condition or
    failure recovery for the adult.
- **Score 1**
  - **N1.1** [ext] The helper is told to demonstrate or explain the result *before* the child
    observes, or to build it for the child. Basis: BONA11 (preschool evidence: demonstration
    "narrowed subsequent exploration"); TAKEOVER; Ev §9.
  - **N1.2** [ext] Running the session needs outside knowledge, searching, or hidden
    preparation that is not in the booklet. Basis: NSTA20 (Ev §K: "materials, directions,
    guiding questions and safety information should support implementation outside
    school").

**Band differences** (Ev §9):
- **6–8:** the helper does more read-aloud and motor support, and prompts are oral or
  picture-based.
- **9–12:** the helper invites the child to plan and justify comparisons and steps back
  more.
- In both bands: "neither age band benefits from an adult silently compensating for missing
  instructions".

**Pitfalls.**
- More adult talk is not better support: quality matters more than quantity (Ev §9, PCI25).
- A scripted Q&A that turns into a quiz (QUIZ).
- Session minutes are a *budget*, not a concentration span. A 10-minute lab task with 4- and
  6-year-olds "cannot establish the duration" of a family session (WHITE17, Ev §9). Do not
  penalise a session for not being "attention-span sized".
- A Grown-up check that copies the generic safety list without episode-specific actions
  (F may pass it; N should not score it 5).

**Basis table.**

| Anchor | N5.1 | N5.2 | N5.3 | N5.4 | N5.5 | N3.1 | N3.2 | N1.1 | N1.2 |
|---|---|---|---|---|---|---|---|---|---|
| Basis | external | external | external | external | project | external | project | external | external |

---

## P — Pathway flexibility

**Remit.** The Core + Optional framework (HUMAN_DIRECTIVES 3) works for every family. P
checks that:
- band and difficulty labels are present and honest
- each episode states its prerequisites (earlier episodes and skills)
- an Optional episode (`MC+1…`) can be entered from its stated Core branch point
- the 6–8 and 9–12 variants are real, not cosmetic
- the session cap is respected

At whole-set level (U4.8), P checks that the paths documented in `design/JOURNEY.md` (Core
only, Core plus side-quests, filtered by age or difficulty) are all walkable.

**Inputs** (rule 30 extended):
- the artefact
- `judges/JUDGES.md` (letter P)
- `design/GUIDANCE.md`
- `experiments/<id>/spec.md`: band, difficulty 1–3, session minutes, matrix row, builds
  on, and for Optional episodes the branch-point Core episode and the skills it supplies
- `content/<id>/premise.md`
- `design/JOURNEY.md`
- `content/map/stations.yaml`
- `release/INDEX.md`
- for Optional episodes: the `spec.md` of the branch-point Core episode
- for built episodes: `story.md`

**Questions.**
1. Are the band(s), difficulty (1–3), session minutes, matrix row and prerequisites stated
   in every place a family looks (`spec.md`, `INDEX.md`, the booklet or premise)? Are they
   honest when compared with neighbouring episodes?
2. Can a family that has done *only* the stated prerequisites (for an Optional episode: its
   Core branch point) run this episode? That means no skill, part or device introduced
   elsewhere is needed, and missing a week is not treated as failure.
3. Are the 6–8 and 9–12 variants different in what the child *does* (role, reading, steps,
   who does what, kind of reasoning), and does each fit its cap of 45 or 60 minutes?

**Anchors.**
- **Score 5**
  - **P5.1** [ext] There is a complete Core route, and Optional episodes are clearly marked as
    optional. Skipping or pausing is presented as normal, not as a broken streak. Basis:
    Ev §10 practitioner retention rule: "Offer a complete core route and clearly optional
    extensions; avoid defining ordinary interruptions as failure" (VTT24). Ev §8: "Permit
    re-entry after missed episodes" (a practitioner hypothesis, as labelled there).
  - **P5.2** [ext] Prerequisites are stated as specific episodes or skills, and the booklet
    briefly recaps what is needed from them, so entry from the branch point works. Basis:
    NGSS-K5 (Ev §H, prerequisites "explain the sequence"); Ev §H score 1 names
    "prerequisites appear without introduction" as a failure.
  - **P5.3** [ext] The band variants differ in kind:
    - 6–8: concrete choices, manipulation, oral or picture prediction, supported noticing
    - 9–12: consequential design decisions, written prediction with a reason, fair test,
      recording, CER

    Basis: Ev §C and §G age-band adaptations (NGSS-F, NGSS-ETS). Rule 12 requires the
    differences in role, reading, steps and who does what.
  - **P5.4** [ext] Materials, preparation and time are visible in `INDEX.md` and the premise,
    so a family can choose before committing. Basis: Ev §10 (NSTA20, VTT24).
  - **P5.5** [proj] Labels are present and consistent. Difficulty is honest under this
    rule: 1 = no new skill or device beyond the prerequisites; 2 = one new skill or device;
    3 = two or more, or a fit adjustment or fine-motor demand. Session minutes are within
    the cap for each band claimed. *Practitioner rule of thumb (project); the evidence file
    gives no difficulty scale.*
- **Score 3**
  - **P3.1** [proj] The labels are present, but the difficulty is inconsistent with
    neighbouring episodes, or the prerequisites are vague ("some earlier episodes").
  - **P3.2** [ext] The 9–12 variant differs only cosmetically (more text, the same task).
    Basis: Ev §E — "chronological age alone is not a reading-level measure" (CCSS-3F); Ev §C
    and §G adaptations, as in P5.3.
- **Score 1**
  - **P1.1** [proj] An Optional episode cannot be run from its stated branch point, because
    it needs a skill, part or device from a later Core episode or from another Optional
    episode. Or the episode has no band or difficulty label.
  - **P1.2** [ext] Missing an episode is framed as failure, or progress depends on
    completing every episode in order. Basis: Ev §10, Ev §8 (VTT24, DECI99).
  - **P1.3** [proj] The claimed band's session time exceeds its cap (45 / 60 minutes), with
    no split. *Project parameter — practitioner rule of thumb*, per Ev §9: "Treat 45/60
    minutes as your maximum family-session budgets."

**Band differences.** P is about the bands themselves. A "both" episode must pass P5.3 for
each band. A single-band episode must say what a child from the other band could do instead
(for example "9–12 may lead and explain to a younger sibling").

**Pitfalls.**
- A difficulty label set to balance the index rather than to reflect the task.
- "Optional" episodes that quietly introduce a skill the Core relies on later.
- Paths that work on paper but leave a family filtered to "6–8, difficulty 1" with long gaps
  between stations. At whole-set level, check the filtered paths.
- **Thin evidence:** no study validates a Core/Optional structure, a difficulty scale or an
  annual dose (Ev §10: "Evidence for an optimal year-long weekly dose is thin").

**Basis table.**

| Anchor | P5.1 | P5.2 | P5.3 | P5.4 | P5.5 | P3.1 | P3.2 | P1.1 | P1.2 | P1.3 |
|---|---|---|---|---|---|---|---|---|---|---|
| Basis | external | external | external | external | project | project | external | project | external | project |

---

## Q — Picture–part fidelity (visual)

**Remit.** Every assembly and step figure in the rendered booklet matches the actual printed
parts. Q checks:
- part count, shape and orientation
- a step order the real geometry allows
- labels and callouts that point at real features

**Q must look at the images.** It opens and views the mesh renders and the booklet page
renders with the image-reading tool. A Q verdict whose `evidence` does not name specific PNG
files (for example `cad/preview/cradle.png` against `page-3.png`, step 2) is invalid. It is
re-dispatched once and then recorded as "not run" (MASTER_PROMPT §7), never as a pass.

**Inputs** (rule 30 extended):
- the artefact
- `judges/JUDGES.md` (letter Q)
- `design/GUIDANCE.md`
- `experiments/<id>/cad/preview/*.png` (renders of the STL meshes)
- `dist/preview/<id>/page-*.png` (booklet pages)
- `content/<id>/story.md` (the Build section, parts ×N)
- `content/<id>/illustrations/*.svg` (to read callout text)
- `experiments/<id>/spec.md` (parts list, counts, functions)
- `print_notes.md` (print orientation, so it is not confused with assembly orientation)
- CAD source parameter names (to confirm that a labelled feature such as "wedge slot" exists)

**Questions.**
1. Does every printed part appear in the booklet in the right count, with recognisable shape
   and features? Does any picture show a part that does not exist, or leave out one that
   does?
2. Do the step pictures show parts in an orientation and order the real geometry allows?
   (For example: a part cannot be inserted after the one blocking it is glued, and a left
   part must not be shown mirrored.)
3. Do labels and callouts point at real features (bore, slot, adjustable wedge, alignment
   key) at the right place on the part?

**Anchors.**
- **Score 5**
  - **Q5.1** [ext] Every part in `spec.md` appears in the BOM box and in the step that uses
    it, with ×N matching the CAD. Each picture shows the actual part: same silhouette,
    proportions and distinguishing features as its render. Basis: Ev §7 "Show the actual
    materials, relevant hand action, orientation and resulting state rather than a generic
    'child doing science' scene" (TAKACS18, RICHTER16).
  - **Q5.2** [ext] Labels sit beside their referents and name features that exist on the
    mesh. Basis: Ev §7 "Put a label beside its referent" (RICHTER16).
  - **Q5.3** [ext] The step sequence is physically feasible with these parts. Each panel
    shows one meaningful action and the resulting state. Basis: Ev §7: "single meaningful
    action per panel" is a *practitioner starting rule, not a researched maximum*.
  - **Q5.4** [ext] Fidelity is judged on page PNGs rendered at A4 print scale, not on
    enlarged artwork. Basis: Ev §7 practitioner verification rule.
  - **Q5.5** [proj] The part illustrations in `design/style/assets.svg` are derived from the
    CAD renders (same proportions), so a CAD change triggers an illustration change. Basis:
    project guidance (rule 39, GUIDANCE §5.1).
- **Score 3**
  - **Q3.1** [proj] Parts are recognisable, but one feature is wrong or missing (a hole on
    the wrong face, a slot not drawn), ×N is off by one, or a callout points near the feature
    but not at it. The step can still be done with the adult reading the text.
- **Score 1**
  - **Q1.1** [ext] A picture misrepresents the assembly: it shows a part that does not exist,
    omits a required part, shows an impossible orientation or order, or uses a generic
    placeholder in place of the real part. Basis: Ev §D score 1 "Images misrepresent the
    assembly or phenomenon, conceal critical actions" (TAKACS18, SUND20).
  - **Q1.2** [proj] The CAD previews or page PNGs are missing, so fidelity cannot be checked.
    This is FAIL-equivalent: the fix is to render them (rule 40).

**Band differences.**
- **6–8:** the picture carries the step alone (GUIDANCE §5.2), so *any* mismatch on a 6–8
  step is blocking.
- **9–12:** labels may carry more of the explanation (Ev §D), but they must still match the
  geometry.

**Pitfalls.**
- A beautiful generic illustration that is "close enough".
- Print-bed orientation from `print_notes.md` mistaken for assembly orientation.
- Mirrored or rotated parts, and scale drift between steps.
- Parts told apart only by colour (this also fails R).
- A render taken from a camera angle that hides the feature a step depends on. Ask for a
  second view rather than guessing.

**Basis table.**

| Anchor | Q5.1 | Q5.2 | Q5.3 | Q5.4 | Q5.5 | Q3.1 | Q1.1 | Q1.2 |
|---|---|---|---|---|---|---|---|---|
| Basis | external | external | external (practitioner rule in evidence) | external (practitioner rule in evidence) | project | project | external | project |

---

## R — Accessibility and inclusion

**Remit.** R checks:
- type size ≥ 11 pt and a dyslexia-friendly layout
- meaning never carried by colour alone, so pages stay legible in greyscale
- fine-motor demands matched to the band, with an alternative for less dexterous children
- nothing that assumes a garden, a car or a large budget
- representation: here only the *accessibility* half (varied families, appearances and
  abilities as ordinary participants). The role-distribution half is judge D, and language is
  judge E.

**Inputs** (rule 30 extended):
- the artefact
- `judges/JUDGES.md` (letter R)
- `design/GUIDANCE.md` (§2 Inclusivity, §5.2 layout)
- the rendered booklet PDF and `dist/preview/<id>/page-*.png`, **viewed as images**;
  the judge may make greyscale copies in `scratch/`
- `templates/booklet-base.css` and `templates/booklet-a4.css` (font sizes and line
  spacing, read-only)
- `content/<id>/story.md`
- `experiments/<id>/spec.md` (BOM, steps, who does what)
- `design/STORY_BIBLE.md` (the cast)

**Questions.**
1. Is body text ≥ 11 pt (map labels ≥ 9 pt), with a dyslexia-friendly layout? Does every
   page read in greyscale, with no meaning carried by colour alone?
2. Do the fine-motor demands of each step match the band, with an easier alternative (a
   bigger grip, a jig, or the adult doing the fiddly step) for less dexterous children?
3. Does the episode avoid assuming a garden, a car, a large budget, a particular home or a
   particular family? Are varied families, appearances and abilities shown as ordinary
   participants?

**Anchors.**
- **Score 5**
  - **R5.1** [proj] Body text is ≥ 11 pt, map labels ≥ 9 pt and margins ≥ 10 mm, checked in
    the CSS and on the page PNG. *Project parameters (GUIDANCE §5.2) — practitioner rule of
    thumb.* Ev §7: "No defensible universal words-per-page, font-size or panel-count
    prescription was located."
  - **R5.2** [proj] No information is carried by colour alone: every colour cue is doubled
    by a shape, pattern, label or position, and a greyscale copy of each page keeps every
    instruction readable. *WCAG-style practitioner rule ("use of colour"), labelled as such;
    it is not sourced in the evidence file.* It is also project guidance (GUIDANCE §2, §5.2).
  - **R5.3** [proj] The layout is dyslexia-friendly:
    - left-aligned, ragged-right text (not justified)
    - a plain sans-serif face
    - generous line spacing (about 1.4 or more)
    - no all-caps or italic paragraphs
    - no text over busy images
    - strong text/background contrast

    *WCAG-style and dyslexia-style-guide practitioner rules of thumb, labelled as such; none
    is in the evidence file.*
  - **R5.4** [ext] Fine-motor demands are assessed per band. Every 6–8 step that needs
    precise force or small manipulation has an alternative (the adult does it, a jig, a
    larger part). Basis: Ev §9 "Younger children may need more read-aloud and motor support";
    Ev §A practitioner adaptation "test the younger band's actual handling and assembly
    demands separately".
  - **R5.5** [ext] Practical access: nothing assumes a garden, outdoor space, car, specific
    appliance or extra spending beyond the declared top-up. Indoor alternatives are given
    for outdoor steps. Basis: NSTA20 (Ev §B): families "may lack the items, preparation time
    or storage"; Ev §11: "assess practical access as well as visibility".
  - **R5.6** [ext] Varied families, appearances and abilities appear as ordinary
    participants. Disability is not a plot problem to be fixed, and there are no token
    single appearances. Basis: Ev §11 editorial rule (MASTER17, NSTA20). Ev §11 notes that
    "the breadth of this inclusion policy exceeds the specific causal evidence retrieved".
- **Score 3**
  - **R3.1** [proj] One figure relies on colour plus a label that is itself colour-only, or
    one caption falls below 11 pt, or a 6–8 fine-motor step has no alternative but the adult
    could reasonably step in.
  - **R3.2** [ext] An outdoor or space assumption has only a weak indoor alternative, or
    families shown are uniform. Basis: Ev §11, NSTA20.
- **Score 1**
  - **R1.1** [proj] An instruction depends on colour alone ("join red to red") and is lost in
    greyscale, or body text is below 11 pt. *Practitioner rule, as R5.1 and R5.2.*
  - **R1.2** [ext] A required 6–8 step needs fine manipulation with no alternative, or the
    episode needs a garden, a car or an unlisted purchase. Basis: Ev §9, Ev §B (NSTA20).

**Band differences.**
- **6–8:** text is read aloud, so motor access and picture legibility weigh most.
- **9–12:** children read alone, so type size, layout and contrast weigh more; fine-motor
  alternatives are still offered.
- Stereotype effects occur at the younger end, so representation matters in both bands
  (Ev §11, BIAN17, DOSCI19).

**Pitfalls.**
- Diverse pictures alone are "not an established intervention package" (Ev §11). Check
  access and participation, not a head count.
- A dyslexia-friendly font set in justified text.
- A greyscale check done on a backlit screen only. Use the desaturated PNG.
- A "younger sibling can help" line that hides a fine-motor barrier.
- Evidence for every layout number here is absent from the evidence file (Ev §7). R's
  layout anchors are project and practitioner rules, so verdicts must not cite them as
  research.

**Basis table.**

| Anchor | R5.1 | R5.2 | R5.3 | R5.4 | R5.5 | R5.6 | R3.1 | R3.2 | R1.1 | R1.2 |
|---|---|---|---|---|---|---|---|---|---|---|
| Basis | project | project (WCAG-style practitioner) | project (practitioner) | external | external | external | project | external | project | external |

---

## Added checks (HUMAN_DIRECTIVES 12, 2026-11-18) — each judge applies its own line
- **E (pass/fail item E-names):** every person and named subject drawn in the booklet is named aloud in a bubble or caption inside the comic by page 4, and page 2 has a Who's who strip (face + name) for every character in the booklet. Fails → score ≤ 3.
- **E and R (plain English):** events are stated plainly, with no idioms, set-up-less jokes or implied prior objects (e.g. "its funny wheel is gone" with no wheel shown before); no "like in adventure N" back-references — the needed idea is restated in one sentence. R judges it for non-native readers and translation.
- **D (page 12):** the activity follows design/PAGE12_ROTATION.md for this adventure, is tied to the adventure's idea, and is not the generic "characters + device" line art.
- **B (From home):** page 2 splits **Needed** (the experiment fails without it) from **Nice to have**; any item in Needed that the experiment can do without is a blocking fix. Recording is "say it or write it".
- **A and K (knob, MC-1/MC-2):** crank-knob peg Ø 6.0 × 4.0 mm with a 1 mm root fillet in a Ø 6.3 mm slip-fit hole; a knob that can pop out is acceptable, a peg that can snap is not.
- **A, B and N (pages and print weight, HUMAN_DIRECTIVES 25, 2026-12-03; for episodes built from that date, not the nine passed before):** the number of pages (12, 14 or 16) comes from `tools/page_ladder.py` and the print tier (light, medium, heavy, very heavy) from `tools/cad_check.py`. Neither is a fail by itself, and the words "hard cap" in A's items mean the tier rule. **A:** a medium print needs its `Shrink pass:` line in spec §8 and a heavy one also its `Heavy print:` line; a missing line is a blocking fix; a heavy or very heavy print cannot score 5. **B:** a heavy or very heavy print cannot score 5; a 4 needs the `Heavy print:` reason to be credible (the experiment works, stands steady or is safe because of it). **N:** a 16-page booklet cannot score 5; a 4 needs the instruction pages to read once, in order, with no step the adult could skip. What stays pass/fail: every part fits the bed and has its 180 mm plates; no safety line cut or shrunk; type ≥ 11 pt.

## Gate

The **cheap gate** is **A, B, F, K, L, Q**. It runs first on every built item, with the
normal thresholds: A, B, K and Q need 4 or 5; F and L need 5. The full panel runs only when
every gate judge passes. Q is in the gate because a picture–part mismatch invalidates the
visual and written judging that follows.

This supersedes the five-judge gate in `GUIDANCE.md` §6 and MASTER_PROMPT U4.6c step 4,
under HUMAN_DIRECTIVES 2. Those two passages still list ten judges and need a one-line
update by the orchestrator.

**Scope.** Optional episodes (`MC+1…`) are PREPARED only (spec and premise), and the
panel applies to BUILT episodes. As a project recommendation, P (and F on the spec) may
screen a PREPARED episode. That screening is not a pass, and a judge that cannot run for
lack of artefacts is "not run" (§7).

## Pass rule

From 2026-12-05 an episode also passes through the closing check described under "Rounds" (HUMAN_DIRECTIVES 26). F and L at 5 are never waived.

**From 2026-12-05 (HUMAN_DIRECTIVES 27), for episodes not yet passed:** judges C, D, E, H and P pass at 3 or more. Their rubrics and scores are unchanged, their rows go to the fixer, and a row of theirs that is about safety or a wrong instruction is blocking whatever the score. K, M, Q, A, R, B, N and G still need 4.

Unchanged. Every judge scores 4 or 5, and judges F (Safety) and L (Licence) are checklists
that must score 5. This applies over the full current set of 15 verdicts. A missing verdict
is "not run", never a pass.

## Rounds

**From 2026-12-05 (HUMAN_DIRECTIVES 26), for every episode not yet passed:** at most **3 rounds**, no rework cycle. Round 1 is the full panel. Later rounds run the judges under their pass line plus F and L (`tools/judge_plan.py`; at most 2 `--touched` letters). After round 2, `tools/judge_plan.py <id> --decide` says what happens: when F and L are at 5, no judge is under 3 and at most 4 judges are at 3, the episode is closed by one fixer pass, F and L once more, and one closing checker (`experiments/CLOSING_CHECK_BRIEF.md`) who confirms every blocking row; it is then passed, with the judges still at 3 listed as its notes in `release/GAPS.md`. The rubrics, the scores and rule 30 are unchanged; the lines below stay true for the nine booklets passed before.

- Every dispatch of any judge, whether gate or full panel, is one round, numbered
  `round-N/`.
- An item gets at most **4 rounds** (`MAX_JUDGE_ROUNDS_PER_ITEM`).
- Reaching the cap without passing makes the item **HELD**: it is not shipped, and its open
  fixes go to `release/GAPS.md`. This applies in the gate exactly as in the panel.
- After fixes, re-run the judges below the pass line plus F and L. Every other judge carries
  its earlier score with `carried_from_round` set.
- Judges never see each other's verdicts, earlier rounds or the author's reasoning
  (rule 30).

## Cards

The activity cards of the Optional episodes (`+` in the id; HUMAN_DIRECTIVES 34, 2026-12-23): 4 pages, or 6 when the safety text or the steps do not fit; English only; no comic, no characters, no map page, no activity page. The page plan is `tools/booklet_format.py <id>`, the format `design/CARD_TEMPLATE.md`.

- **Panel:** seven judges: F and L at 5; K, M, Q, A and R at 4. The story, engagement, journey and facilitation judges (B, C, D, E, G, H, N, P) do not run; the writer checks their few lines that still apply in the self-review (`experiments/CARD_B_BRIEF.md`).
- **Rubrics:** unchanged. A criterion about the comic, the characters, the story, the map or the activity page does not apply and never lowers a score. An input that a card does not have (`premise.md`, `script.md`, `design/STORY_BIBLE.md` for the cast) is not missing. Every safety item of F applies in full: fewer pages are never a reason for a missing line.
- **Rounds:** every round runs all seven on the same files, so nothing is carried. At most 2 rounds, then one closing round. The closing round needs F and L at 5, no judge under 3, at most 2 judges at 3 and a closing checker who confirms every blocking row (`experiments/CLOSING_CHECK_BRIEF.md`).
- An Optional episode whose `experiments/<id>/pages.json` records 12, 14 or 16 pages is a booklet in the long format: the full panel and every rule above.

## Which judges see what

Every judge sees the artefact, `judges/JUDGES.md` (its own letter), and `design/GUIDANCE.md`.
The extras are listed below; ✓ means the judge also sees that file. "Booklet" means the
rendered `dist/pdf-a4/<id>` file; "pages" means the PNGs in `dist/preview/<id>/`.

| File | A | B | C | D | E | F | G | H | K | L | M | N | P | Q | R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `experiments/<id>/spec.md` | ✓ (BOM) | ✓ | ✓ | | | ✓ | ✓ | ✓ | ✓ | | ✓ | ✓ | ✓ | ✓ | ✓ |
| `cad/` source, meshes, `check_mesh` output | ✓ | | | | | ✓ (sizes, magnets) | | | ✓ (fit params) | ✓ (licence note) | | | | ✓ (param names) | |
| `cad/print_notes.md` | ✓ | | | | | ✓ | | | ✓ | | | ✓ (time) | | ✓ (orientation) | |
| `cad/preview/*.png` | | | | | | | | | ✓ | | | | | ✓ **viewed** | |
| `experiments/<id>/expected.md` (when it exists) | | | | | | | | | ✓ | | ✓ | | | | |
| `print/compatibility.md` | ✓ | | | | | | | | | | | | | | |
| `bom.md` and the booklet BOM box | | ✓ | | | | ✓ | | | | | | | | | |
| `release/topup_ledger.csv` | | ✓ | | | | | | | | | | | | | |
| booklet | | ✓ (BOM box) | ✓ | ✓ | ✓ | ✓ | | | ✓ | | | ✓ | | | ✓ |
| pages | | | ✓ | ✓ **viewed** | | | | | | | ✓ | ✓ | | ✓ **viewed** | ✓ **viewed** |
| `content/<id>/story.md` | | | | | ✓ | ✓ | ✓ | | | | ✓ | ✓ | ✓ (built) | ✓ | ✓ |
| `content/<id>/premise.md` | | | ✓ | | | | | ✓ | | | ✓ | | ✓ | | |
| `content/<id>/illustrations/*.svg` | | | | | | | | | | | | | | ✓ | |
| `design/STORY_BIBLE.md` | | | | ✓ | ✓ | | | | | ✓ | | | | | ✓ (cast) |
| `design/comparison_set.md` | | | | ✓ | ✓ | | | | | ✓ | | | | | |
| `design/style/` | | | | ✓ | | | | | | | | | | ✓ (assets.svg) | |
| `design/JOURNEY.md` | | | | | | | | ✓ | | | | | ✓ | | |
| `content/map/stations.yaml` and the map render | | | | | | | | ✓ | | | | | ✓ (stations) | | |
| `release/INDEX.md` | | | | | | | | | | | | | ✓ | | |
| branch-point Core `spec.md` (Optional episodes) | | | | | | | | | | | | | ✓ | | |
| `NOTICE.md`, `research/url_ledger.csv` | | | | | | | | | | ✓ | | | | | |
| `templates/booklet-*.css` (read-only) | | | | | | | | | | | | | | | ✓ |
| Repository run (U4.8): `quarantine/`, `.gitignore`, `LICENSE` | | | | | | | | | | ✓ | | | | | |

## Evidence coverage

Counts are of anchor criteria (scored judges) and checklist items (F, L), as tagged above.
- **"External"** means the criterion rests on a finding cited from `perplexity_evidence.md`.
  This includes items that the evidence itself labels as practitioner rules derived from
  cited evidence (for example Q5.3 and Q5.4).
- **"Project"** means `basis: project guidance, not external evidence`.
- **"Both"** means a project rule made checkable by an external finding.

| Judge | External | Project | Both | Thin or absent areas (from the evidence file) |
|---|---|---|---|---|
| A | 6 | 3 | 0 | No universal clearance, wall, print-time or filament cap. All numbers are project parameters. LW-PLA safety for child gliders is not studied (Ev §13). |
| B | 4 | 3 | 0 | Dimension rated **thin**. No research-derived budget or kit size. 25 EUR is a project parameter. |
| C | 5 | 3 | 0 | No validated hook formula, repeat count, "show a friend" rule or 45/60-minute limit. |
| D | 5 | 3 | 0 | No validated aesthetic score or mascot-distance threshold. Distinctiveness uses the rule 37a criteria. |
| E | 6 | 4 | 0 | Voice, joy and serial endings are **thin**. Words-per-sentence, words-per-page and FK limits are project parameters. |
| F | 2 | 7 | 10 | Strong for established hazards. The exclusions are programme policy. U.S. sources only, with no EN 71 / ISO 8124 assessment. No safe launch energy. |
| G | 6 | 1 | 0 | "One clear concept" is a programme constraint. No step or prompt counts. |
| H | 5 | 2 | 0 | Map, route length and season rules are absent. |
| K | 5 | 0 | 0 | Dimension rated **thin**. No first-try success rate or failure threshold. |
| L | 1 | 2 | 8 | Strong for licence obligations. **Thin** for any originality distance metric. |
| M | 6 | 2 | 1 | No misconception inventory in the evidence. M relies on domain knowledge with "not established" and low confidence where unsure. |
| N | 7 | 2 | 0 | No session-length or attention-span rule (Ev §9). The parent–child interaction evidence is mixed (81 studies). |
| P | 6 | 4 | 0 | **Thin**: no evidence for a Core/Optional structure, a difficulty scale or an annual dose. |
| Q | 5 | 3 | 0 | The instruction conventions are practitioner rules inside the evidence. There is no fidelity metric. |
| R | 5 | 5 | 0 | The layout numbers (11 pt, contrast, spacing) have **no** source in the evidence file. They are WCAG-style or project practitioner rules. Representation is moderate (Ev §11). |
| **Total** | **74** | **44** | **19** | 137 anchor criteria and checklist items |

The external count for K includes K5.3, whose time cap values are project parameters. The
anchors whose basis is wholly project guidance are listed in each judge's basis table.

