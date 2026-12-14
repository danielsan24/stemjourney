# Comparison set for the distinctiveness check (U4.4, rule 37a)

**How it was built.** The set holds the commercial programmes of source group (1) in `research/RESEARCH_REPORT_v2.md` and `research/candidates.jsonl`, ranked by how many candidates cite them (seeds included), capped at 12. The mascot or protagonist recorded for each comes from the candidate `mascot` field filled in during U1.3. When a programme's mascot is not documented, it is listed as `not documented — no comparison possible`, and it counts as DISTINCT.

| # | Programme (factual mention) | Candidates citing it | Mascot / protagonist recorded | Comparison |
|---|---|---|---|---|
| 1 | A kit publisher (kit families; example booklet provided for analysis, not published) | 69 seed families + CAND-457 and others | none documented in fetched pages. The human-provided story booklet has its own characters; they are deliberately not described or reproduced here. | **Compared** in `design/STORY_BIBLE.md` §8.2: Mira, Teo, Pia, Coil and Ines are all DISTINCT. The table records only our values and the verdicts; their characters are not described here. |
| 2 | KiwiCo | 16 (e.g. CAND-174) | none documented | not documented — no comparison possible |
| 3 | Home Science Tools | 5 (e.g. CAND-201, CAND-182) | none documented | not documented — no comparison possible |
| 4 | Thames & Kosmos / Kosmos | 3 (e.g. CAND-175, CAND-256, CAND-283) | none documented | not documented — no comparison possible |
| 5 | TTS Group | 3 (e.g. CAND-456) | none documented | not documented — no comparison possible |
| 6 | Cornelsen Experimenta | 2 (CAND-227) | none documented | not documented — no comparison possible |
| 7 | 4M | 1 (CAND-269) | none documented | not documented — no comparison possible |
| 8 | Learning Resources | 1 (CAND-225) | none documented | not documented — no comparison possible |
| 9 | hand2mind | 1 (CAND-248) | none documented | not documented — no comparison possible |
| 10 | Bresser Junior | 1 (CAND-284) | none documented | not documented — no comparison possible |
| 11 | Cabaret Mechanical Theatre | 1 (CAND-221) | none documented | not documented — no comparison possible |
| 12 | Nature & Découvertes | 1 (CAND-258) | none documented | not documented — no comparison possible |

**Supplementary set (beyond the rule; stricter than required).** These are well-known children's science or companion characters a reader might associate with our cast: Ada Twist, Rosie Revere, Sid the Science Kid, Ms. Frizzle, Gary the Snail and Turbo. They were compared from general knowledge, not from fetched pages, and are labelled that way in `design/STORY_BIBLE.md` §8. All rows came out DISTINCT.

**Names, catch-phrases and devices to keep out of our content.** Judge L and the U4.8 grep check for these:
- the programme names above, outside factual mentions (rule 37);
- the supplementary character names;
- the catch-phrase "Take chances, make mistakes".
