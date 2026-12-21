# Sol blind pass

Model returned by provider: gpt-5.2-2025-12-11
Run at: 2026-12-21T18:08:37Z
Tokens: input 9699, output 765

---

| id | verdict | reason |
|---|---|---|
| C1 | supported | `scripts/funnel.json` shows `recurring19_distinct: 19`, `recurring19_rows: 228`, `recurring19_documents: 19`, and `recurring19_years: [1973, 2026]`, matching “19 recommendations…228 times…in 19 Metro documents since 1973.” |
| C2 | supported | `scripts/funnel.json` reports `documents_counted: 44`, and `data/sources.csv` provides a `source_url` field for each listed counted document (with `counted` = yes/no), consistent with “The 44 documents we counted, each with its official URL.” |
| C3 | wrong | `scripts/funnel.json` says `documents_counted: 44` but `documents_with_forest_recommendations: 21` (not 19), contradicting “found 19 of them had recommendations specific to the Forest.” |
| C4 | supported | All six labels match keys in `scripts/funnel.json`’s `documents_with_forest_recommendations_list` and appear in `data/sources.csv` with consistent titles/dates (e.g., `Bellevue_Subarea6_1996Update_1996-08-08` titled “Subarea 6 Plan: 1996 Update (Bellevue)” dated August 8, 1996; `WestNashville_Subarea7_2009Update_2009-07-23` titled “West Nashville Community Plan: 2009 Update” dated July 23, 2009). |
| C5 | partly | The “19 recommendations…228 times” and “Since 1973” parts match `recurring19_distinct: 19`, `recurring19_rows: 228`, `recurring19_years: [1973, 2026]` in `scripts/funnel.json`, but “over 53 years” does not match the provided year range (1973 to 2026 is 54 years by subtraction). |
| C6 | supported | `scripts/funnel.json` gives `documents_with_forest_recommendations: 21` out of `documents_counted: 44`, matching “21 of 44…make forest recommendations.” |
| C7 | supported | `scripts/funnel.json` supports “44 Metro documents” (`documents_counted: 44`) and “pulled 1,322 statements” (`workbook_rows_counted: 1322`); the time span aligns with `recurring19_years: [1973, 2026]` (and `core12_years` same). |
| C8 | supported | `scripts/funnel.json` reports `recommendations_forest: 355`, `documents_with_forest_recommendations: 21`, `recurring19_rows: 228`, and `recurring19_distinct: 19`, matching “355…in 21 documents; 228 restate the same 19.” |
| C9 | supported | The provided check record states “all 216 first-corpus statements were matched…” and “the 12 statements added…were checked…”, totaling 228 checks, consistent with “All 228 checked against original sources (research workbook, December 2026).” |
| C10 | supported | `scripts/funnel.json` `status_19` is exactly `Implemented: 1`, `Partly implemented: 17`, `No implementation reported: 1`, matching the one-pager’s “1…implemented…17 partly…1 with no implementation reported.” |
