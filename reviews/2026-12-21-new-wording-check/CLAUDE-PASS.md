# Claude blind pass

Model: Claude (Opus), run in the nhrf Duet thread on 2026-12-21, before SOL-PASS.md landed and without reading it.
Data: the same brief (SOL-BRIEF.md) plus `data/sources.csv` and `scripts/funnel.json` at b560b0e.

| id | verdict | reason |
|---|---|---|
| C1 | supported | funnel.json: recurring19_distinct 19, recurring19_rows 228, recurring19_documents 19, years 1973 to 2026. |
| C2 | supported | documents_counted 44; every counted row in sources.csv has a source_url. |
| C3 | wrong | The page says 19 of the 44 "had recommendations specific to the Forest". funnel.json gives documents_with_forest_recommendations 21. The 19 is recurring19_documents, the documents that hold the 19 recurring recommendations. |
| C4 | partly | The six documents are the right ones. The labels in the brief are file keys, not the titles in sources.csv, and the dates in them are Planning Commission vote dates. |
| C5 | supported | 2026 minus 1973 is 53. 228 and 19 match funnel.json. |
| C6 | supported | 21 of 44 matches funnel.json. |
| C7 | partly | 44 documents, 1973 to 2026 and 1,322 statements match. "Planning Commission records adopting 12 community plans": the 12 records adopt versions (original and updates) of 6 community plans, and 4 of the 12 are staff reports, not adoption records. The 1,322 statements also cover floodplains, sewers and funding, not only forests, trees, open space and slopes. |
| C8 | supported | recommendations_forest 355, documents_with_forest_recommendations 21, recurring19_rows 228, recurring19_distinct 19. |
| C9 | supported | The check record covers the 216 first-corpus rows and the 12 added rows. |
| C10 | supported | status_19: Implemented 1 (P14, urban forestry), Partly implemented 17, No implementation reported 1. |
