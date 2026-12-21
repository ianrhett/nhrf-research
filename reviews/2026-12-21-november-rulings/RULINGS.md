# Operator rulings on the six first-corpus rows challenged in November (2026-12-21)

The November review left six first-corpus rows open: four group assignments challenged by the ChatGPT audit (`reviews/2026-11-20/ONE-PAGER-FACT-CHECK.md`, finding F08) and two rows where the two Claude reviews split (`verification/wp-c2/reconciliation-summary.md`). The operator ruled on all six on 2026-12-21 ("All your picks"). Row numbers are Commitments sheet rows on main at b560b0e.

| Row | Source, page | Text (start) | Was | Ruling |
| --- | --- | --- | --- | --- |
| 1501 | 1981 General Plan, p.89 | "It is recommended that sewer extension into such areas be financed in part by those benefitting..." | P03 | Keep P03 |
| 783 | NEA 1973, p.98 | "...If development is dependent on site sewerage disposal systems, it is apparent that development needs to be planned with the aid of soil data." | P03 | Keep P03 |
| 1185 | NashvilleNext CCM T2 Rural, p.9 | "...Achieving and maintaining healthy watersheds requires that new development in T2-RA areas be sensitively designed." | P01 | P17 |
| 87 | Plan to Play 2017, p.177 | "Site Selection: Prefer location which can preserve natural resources on-site..." | P13 | Keep P13 |
| 1528 | Concept 2010, p.20 | "Preserve floodplain and other areas necessary to a greenbelt system linking major open spaces." | P08 | P18 |
| 1000 | MS4 Annual Report FY19, p.16 | "Parks has partnered with Friends of Warner Park to work with the firm of Lord and Winter to evaluate and identify 10 stream segments..." | type recommendation | type commitment (stays counted) |

Applied by editing `data/promise_groups.csv` and the Commitments sheet, then rerunning `promise_groups_apply.py --write`, `promise_counts.py`, `recommendations_tab.py` and `count_funnel.py`. No number was typed by hand.

Effect: 19 recommendations, 228 times, 19 documents, 646 recommendations, 355 forest recommendations in 21 documents, and the status tally are unchanged. Per-recommendation counts for P01, P08, P17 and P18, the core-12 total and the type split move, as `scripts/funnel.json` shows in this change.
