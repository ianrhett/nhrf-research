# NHRF Claims Inventory

## Corpus-level Claims

### Claim 1: Recommendation Count
- **Claim:** Metro Nashville recommended forest and conservation action 216 times
- **Source:** README.md line 5; one-pager v1.8.1 title
- **Citation:** `verification/executive-verdict.md` (ratified verdict on the count)
- **Status:** VERIFIED (executive-verdict.md; independent original-source reviews both agree on 216)

### Claim 2: Implementation Status Distribution
- **Claim:** "one is classified implemented, 17 partly implemented, and 1 with no implementation reported"
- **Source:** README.md line 5
- **Evidence:** Derived from `data/recommendations.csv` status column
- **Status:** Requires cross-check between data and public claim

## Nineteen Promise Status Claims

Each of the 19 forest and conservation recommendations in `data/recommendations.csv` asserts a status (Implemented, Partly implemented, or No implementation reported). Each status assertion includes:
- **promise_id:** P01 through P19
- **recommendation:** The text of the recommendation
- **status:** One of three values
- **what_was_done:** Implementation narrative
- **evidence:** Citation(s) to supporting sources

### Individual Promise Claims

| Promise | Status | Evidence Citation | Source Location |
|---------|--------|-------------------|-----------------|
| P01 | Partly implemented | RECOMMENDATIONS-IMPLEMENTATION.md P01; Subdivision Regulations Ch. 4; BL2022-1121; pair 21 | data/recommendations.csv row 2 |
| P02 | Partly implemented | P02; RS2025-1549; FY2027 CIB 24AD0001 | data/recommendations.csv row 3 |
| P03 | Partly implemented | P03; MPC minutes 2016-05-26; NashvilleNext Vol. II LUTI Policy 9.4; MWS Single Family Residential Development Guide 2026; MWS Multifamily and Commercial Development Guide 2026; MWS Introduction to Development Guides 2026; Metro Parcel Viewer parcel 06900000100 (read 2026-12-09); Metro ePermits APN 06900000100 search (read 2026-12-09); verification/permits/2026-12-09-best-brands-parcel-06900000100.md; Metro ePermits T2025010292 detail (read 2026-12-09); Metro Parcel Viewer parcels 05800020000 and 06800001201 (read 2026-12-09) | data/recommendations.csv row 4 |
| P04 | Partly implemented | P04; MPC minutes 2016-04-28 (RS2016-104); Subdivision Regulations 4-1.2; BL2021-944; BL2021-954; BL2022-1646; Open Space Plan 2011; NashvilleNext Vol. IV action 141; Council Ordinances Archive 2015-2019 | data/recommendations.csv row 5 |
| P05 | Partly implemented | P05; BL2006-1046; BL2022-1121; pairs 13 and 22 | data/recommendations.csv row 6 |
| P06 | Partly implemented | P06; BL2022-1122; BL2022-1409 (withdrawn); pair 23 | data/recommendations.csv row 7 |
| P07 | Partly implemented | P07; Urban Tree Canopy Assessment 2023; BL2021-972 | data/recommendations.csv row 8 |
| P08 | Partly implemented | P08; RS2025-1556; FY2027 CIB 27DS0031; pairs 2, 14, 18, 25 | data/recommendations.csv row 9 |
| P09 | Partly implemented | P09; Plan to Play 2026; pairs 1, 6-9, 12 | data/recommendations.csv row 10 |
| P10 | Partly implemented | P10; pair 19 | data/recommendations.csv row 11 |
| P11 | Partly implemented | P11; RS2009-941; BL2017-725 | data/recommendations.csv row 12 |
| P12 | No implementation reported | P12; pair 26 | data/recommendations.csv row 13 |
| P13 | Partly implemented | P13; Park Board Policy 3000.45; pair 15 | data/recommendations.csv row 14 |
| P14 | Implemented | P14; BL2021-829; BL2021-972; BL2026-1287 | data/recommendations.csv row 15 |
| P15 | Partly implemented | P15; MS4 reports | data/recommendations.csv row 16 |
| P16 | Partly implemented | P16; Major and Collector Street Plan; Subdivision Regulations 3-10.5 | data/recommendations.csv row 17 |
| P17 | Partly implemented | P17; BL2022-1122; BL2024-687 | data/recommendations.csv row 18 |
| P18 | Partly implemented | P18; ECS contract 6588720 | data/recommendations.csv row 19 |
| P19 | Partly implemented | P19 | data/recommendations.csv row 20 |

## Citation Verification Notes

1. **RECOMMENDATIONS-IMPLEMENTATION.md:** Referenced in P01 evidence (data/recommendations.csv row 2, `evidence` column) and in verification/claude2-review/implementation.csv row 3 (`primary_source_citation` column). File not found anywhere in this repository.

2. **P03 File Reference:** Evidence cites "verification/permits/2026-12-09-best-brands-parcel-06900000100.md" with intermediate references to "Metro Parcel Viewer parcel 06900000100" and "Metro ePermits APN 06900000100 search". The verification file exists but the evidence column shorthand reference is ambiguous.

3. **P19 Evidence:** No specific citation provided in evidence column (only "P19").

4. **Paired References:** Multiple promises reference "pair N" citations (e.g., P01: "pair 21"). These likely refer to paired recommendations within the 216-record corpus but are not directly resolvable without additional mapping.
