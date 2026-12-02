# NHRF one-pager v1.8.0: every claim and its evidence

**Prepared:** 2026-12-02. **Artifact:** `one-pager/NHRF_Recommended_216_Times_v1.8.0.pdf`.
**Rule:** a claim stays only if a script reproduces it, or an independent primary-source check found it VERIFIED. An absence claim says only what was searched. Everything else was rewritten or cut.

**Evidence used:**
- **Page check** (`scripts/check_216_pages.py`, results in `verification/page-check/`). No model judgment. All 26 source files pass their sha256 against `sources/MANIFEST.csv`. All 216 excerpts are found on their cited page: 213 exact, 1 near-exact (OCR), 2 table matches. 0 not found. Rerun: `python3 scripts/check_216_pages.py`.
- **Count reconciliation** (`scripts/reconcile_wpa.py`, `verification/reconciliation.md`). 55 metrics rebuilt two ways, 0 discrepancies.
- **Two independent record reviews.** Fable (`fable/`) and a second Claude review (`verification/claude2-review/`), compared in `verification/wp-c2/`.
- **Sol's independent check of v1.7.3, 2026-11-27.** Sol downloaded the sources and checked every claim on the page against Metro primary records. Part 1, headline claims A1 to A8: https://github.com/ianrhett/nhrf-research/pull/17#issuecomment-7225814287 . Part 2, P01 to P09: #issuecomment-7225817003 . Part 3, P10 to P19: #issuecomment-7225819331 . Part 4, status judgments: #issuecomment-7225821673 . IDs such as A1.4 and P08.6 below refer to Sol's rows.

**Operator ruling, 2026-12-02:** the count stays 216. A recommendation made five times is a recommendation made five times. Sol's A1.5 (records versus independent events) and its 215 sensitivity for the UFLMP p39 row are noted and not applied.

## Headline claims

| Claim on the page | Status | Evidence |
|---|---|---|
| Recommended 216 times | VERIFIED | Page check 216/216; reconciliation; Sol A1.4, A8 |
| 19 recommendations, 216 times over 53 years, since 1973 | VERIFIED | Sol A1.1, A1.2, A1.6. "The same 19" dropped: P10 and P12 are made once each (Sol A1.3) |
| In 13 documents | VERIFIED | Consolidated documents (NashvilleNext = 1, Plan to Play 2026 = 1); Sol A2.1; reconciliation |
| 1 of 19 implemented (the urban forestry program); 16 partly; 2 with no implementation reported | VERIFIED | Sol part 4 status table. P19 moves from No report to Partly (Sol P19.4). This is the one status change |
| 15 of 32 Metro documents in our count make forest recommendations | VERIFIED | Sol A4.1, A4.2. "We reviewed" became "in our count" (Sol A4.3) |
| Pulled 1,272 statements; 340 forest recommendations in 15 documents | VERIFIED | Sol A5.1, A5.3, A5.4. Dropped "on forests, trees, open space and slopes"; the 1,272 cover the whole counted corpus (Sol A5.2) |
| 216 make the 19 shown here | VERIFIED | Was "restate the same 19" (Sol A5.5) |
| All 216 verified against original sources | VERIFIED | Page check 216/216 on hash-checked originals; two record reviews |
| The 15 documents and their years | VERIFIED | Sol A6.1 to A6.15 |
| O'Connell quote | VERIFIED | Now the full sentence, qualifier included (Sol A7.2). Checked on readyforfreddie.com/15-fixes on 2026-12-02. Source title per Metro's Nov. 21, 2023 policy brief (Sol A7.3) |
| A "no" note means none was found in the records searched | NEW | Scopes every absence note below |

## The 19 row notes

| ID | v1.7.3 note | v1.8.0 note | Basis |
|---|---|---|---|
| P01 | 15% rule only for rural subdivisions; else 20% | 15% rule in rural subdivisions; homes elsewhere 20% | P01.2 and P01.3 VERIFIED (home grading 20%); "else" was too broad, since non-residential rules also reach 15 to 20% |
| P02 | Policy only; master plan budgeted 2024, not started | No rule names the Rim; master plan listed 2024, not started | P02.3, P02.6; a capital-budget listing is not an appropriation (P02.7) |
| P03 | No sewer check against policy | Sewer extension guides have no rural-policy check | P03.5: bounded to Metro Water's public guides |
| P04 | Rural subdivision rules only; no farm zoning | Rural subdivision rules, 3 downzonings; no farm zoning | P04.2 to P04.4 VERIFIED (three downzonings); "only" was UNSUPPORTED (P04.6); P04.7 |
| P05 | 50% recommended; 20% enacted, not on AR2a | 50% recommended; 20% enacted, in R and RS zones | P05.2, P05.5 VERIFIED; "not on AR2a" unresolved (P05.6), dropped |
| P06 | Nothing requires keeping existing trees | No general rule requires keeping existing trees | P06.3: listed historic and specimen trees have limits |
| P07 | Rural canopy held; no rule protects forest tracts | Rural canopy above goal; no rule keeps whole forest tracts | P07.4, P07.5 VERIFIED; P07.7 |
| P08 | No acquisition program; $7M easement line not appropriated | Buys land as chances arise; $7M easement line not funded | P08.1 VERIFIED; P08.10, P08.12 (27DS0031 absent from the adopted FY27 spending plan) |
| P09 | 4,541-acre goal due 2026; others unreported | 4,541-acre goal due 2027; others unreported | P09.4 CORRECTED to 2027; P09.7 |
| P10 | No record found in FY2017 to FY2026 Capital Spending Plans | No record found in FY2018 to FY2026 Capital Spending Plans | P10.2: Finance lists no FY2017 plan, so the search starts at FY2018 |
| P11 | Easements once (2009); no TDR for land | Natural-land easements once (2009); no TDR for land | P11.1: greenway easements are routine; P11.2, P11.7 |
| P12 | No agreement or program found | unchanged | P12.1 |
| P13 | Designation policy 2026; no site plans yet | 14 natural areas designated 2026; plans to follow | P13.2 (14 sites approved Oct. 6), P13.3 (an older Hill Forest plan exists) |
| P14 | Program, tree fund and studies in place | unchanged | P14.3 to P14.5 VERIFIED |
| P15 | Stream buffers only; no glade or invasives plan | Stream buffers and a glade rule; no invasives rule | P15.4: Metro Code 17.28.060 cedar-glade provision; P15.5 |
| P16 | Scenic easements on some roads; no ridgeline rule | Scenic road easements in subdivisions; no rule for views | P16.2, P16.4 |
| P17 | Replacement meets the rule; retention not required | Replacement trees can meet the rule; retention not required | P17.3 |
| P18 | Piece by piece; no mapped system | Piece by piece; natural-systems map expected 2027 | P18.1, P18.3; 14 park natural areas now form an adopted set (P18.4) |
| P19 | No report: No measurable target | Partly: Broad goals; met in part through the rows above | P19.1, P19.4 |

## Data changed with this release

- `data/recommendations.csv` and `data/distinct_promises.csv` P19 now read Partly implemented, with text matching P19.1 to P19.4.
- P14 text no longer says the staff and canopy studies are "in the Metro Code (2021)", which Sol corrected (P14.1, P14.2). It now cites Hazard Mitigation Plan 2026 p222, Metro Code 5.11 and BL2026-1287.
- `methodology/` status counts read 16 partly and 2 no report. "The 19 recurring recommendations" became "The 19 recommendations".

## Not covered here

- **Long-form text for the other 17 rows.** The `what_was_done` text in `data/recommendations.csv` for P01 to P13 and P15 to P18, and the matching text in the workbook `.xlsx`, is not updated here. That text is not printed on the one-pager. Its rewrite is WP-003 (`dispatch/WP-003.md`), drafted in PR #17, which can now follow these rulings.
