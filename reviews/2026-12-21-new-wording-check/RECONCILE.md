# Reconcile: Claude pass and Sol pass on the Dec 16 wording

| id | Claude | Sol | Result |
|---|---|---|---|
| C1 | supported | supported | Agreed. |
| C2 | supported | supported | Agreed. |
| C3 | wrong | wrong | **Both models: the page sentence does not match the data.** Page: "found 19 of them had recommendations specific to the Forest". Data: 21 documents have forest recommendations (the one-pager already says "21 of 44"); 19 documents hold the 19 recurring recommendations. Operator's call on the wording. |
| C4 | partly | supported | Sol checked the file keys only. The staging page itself shows labels like "1996 Bellevue plan adoption minutes" (XO note), so neither pass tested the page's own labels. Logged for the update list; no figure involved. |
| C5 | supported | partly | Sol's reason is an arithmetic slip: 2026 minus 1973 is 53, not 54. "Over 53 years" stands. No change. |
| C6 | supported | supported | Agreed. |
| C7 | partly | supported | Sol had only funnel.json, so it could not test "adopting 12 community plans". Claude: 12 records cover versions of 6 plans, and 4 are staff reports. One-model finding; logged for the update list, not a figure change. |
| C8 | supported | supported | Agreed. |
| C9 | supported | supported | Agreed. |
| C10 | supported | supported | Agreed. |

## Build note

The staging page counts and one-pager v1.8.1 ([nhrf-research PR 43](https://github.com/ianrhett/nhrf-research/pull/43)) were built from funnel.json at b560b0e. Main is now 8da8eeb ([PR 42](https://github.com/ianrhett/nhrf-research/pull/42), the November row rulings), where P01 is 31, P08 15, P17 9, P18 9 in 6 documents, and core12 170. The headline (228 times, 19 recommendations, 19 documents, since 1973) is the same at both commits.
