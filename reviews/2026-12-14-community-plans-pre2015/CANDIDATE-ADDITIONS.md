# Candidate additions against the 19 recurring recommendations

> **Set aside, December 14, 2026.** Per Ian, this second corpus stays separate from the 19 recommendations. This mapping was not part of the two-model check and is not to be applied. See `SECOND-CORPUS/README.md`.

This file is a draft comparison only. Per WP-010 rule 8, nothing here has been applied to
`data/NHRF_Recommendations.xlsx`, `data/recommendation_statements.csv`, any published count, the
one-pager, or `methodology/methodology.html`. It is delivered as a draft pull request against main,
for the operator to accept, reject, or send back.

Statements below are read against the 19 recurring recommendations in `data/recommendations.csv`
(`P01`-`P19`). "Candidate" means the statement's subject matter plausibly matches a P-code; it does not
mean the statement meets this project's bar for a counted statement (that bar -- adopted document,
exact quote, page number, verification -- is applied in `methodology/methodology.html` and was not
re-litigated here).

## Strong candidates

| Statement | Document / year / page | Candidate match | Why |
|---|---|---|---|
| "Protect hillsides -- Prohibit development on hillsides and Highland Rim escarpment." | Joelton Community Plan: 2003 Update, p.3 | **P02** (Preserve the Highland Rim escarpment as a natural landscape) | Names "Highland Rim escarpment" directly, the same language P02 is built on. P02's current evidence spans 1973-1992 (3 documents); this statement is 11 years later than P02's current last_year and from a document not currently in `data/sources.csv`. If counted, it would extend P02's date range to 2003 and add a 4th document. |
| "Protect hillsides -- Prohibit development on hillsides and Highland Rim escarpment." | Joelton Community Plan: 2003 Update, p.3 | **P01** (Keep building off steep slopes, and keep the slopes wooded) | Same statement also matches P01's "building off steep slopes" language. |
| "Mr. Browning stated Natural Conservation policy should be applied over the steeper sloped areas... because slopes of 12 percent and greater predominate and preclude beneficial use for extensive commercial development." | Bellevue Subarea 6 Plan: 1996 Update, p.23 | **P01** | Direct steep-slope development restriction, with a numeric slope threshold (12%), predating P01's currently counted range start of... [P01 spans 1973-2016; this would be an additional 1996 document, not a range extension]. |
| "Conservation Policy has been applied to 76 percent (34,626 acres) of the land in the Bellevue community... areas of steep slopes, problem soils, and floodplains and floodways." | Bellevue Community Plan: 2011 Update, p.10-11 | **P01**, **P08** | Quantifies steep-slope/conservation coverage; also relevant to P08 (buy and protect natural land) in that it reports existing protected acreage rather than a purchase, so it would support P01 more directly than P08. |
| "The West Nashville Community Plan uses Conservation Policy on sensitive lands that are part of a larger regional pattern of hillsides, rivers and creeks." | West Nashville Community Plan: 2009 Update, p.16 | **P01** | Same steep-slope/hillside conservation pattern, a third subarea (after Bellevue and Bordeaux-Whites Creek) making the same commitment independently. |
| "Area 5 - is the future site of Beaman Park... The 1500 acre future park is publicly owned. Major Public Open Space is the policy category applied to public parks and is recommended." | Bordeaux-Whites Creek Subarea 3 Plan: 1997 Update, p.16 | **P08** (Buy and protect natural land on and around the Rim) | Beaman Park already appears in P08's evidence ("Beaman Park grew by 568 acres in 2015"). This 1998-adopted statement is an 18-year-earlier planning commitment to the same park and, if counted, would be the earliest-dated statement currently proposed for P08. |
| "The updated plan recommends the application of Natural Conservation to the floodplain of Whites Creek... this application is similar to the steps we have taken to preserve other significant floodplains throughout the county." | Bordeaux-Whites Creek Subarea 3 Plan: 1997 Update, p.16 | **P18** (Assemble a connected system of protected natural areas and open space) | Describes applying the same conservation policy pattern "throughout the county," consistent with P18's "connected system" framing, though it is narrower (floodplain only, one subarea). |

## Weaker / policy-mechanics candidates (flagged, not recommended without further review)

- Bellevue Community Plan: 2002 Update, p.2 -- Natural Conservation policy language change (narrowing
  where 2-4 du/acre development is allowed). This is a policy-drafting adjustment, not a new commitment
  to act; it is listed for completeness but is a weak match to any of the 19.
- Bellevue Community Plan: 2011 Update, p.12 -- greenway/open space recommendations (Harpeth River
  Greenway extensions). Plausible match to P18, but greenways-as-open-space is already well represented
  in the counted record; marginal value as a new data point.

## Not found / no candidate

- Parkwood-Union Hill (1995 and 2006), Green Hills-Midtown (2005), and the thin Bordeaux-Whites Creek
  2003 and West Nashville "1999 Update" (dated Jan 20, 2000) records contain no statement naming the
  Highland Rim, forest protection, hillside/escarpment protection, or tree canopy. See each plan's
  `EXTRACT-*.md` for the full statement list and why.
- The five not-found-online original plans (Joelton 1992, Bordeaux-Whites Creek 1992, Bellevue 1990,
  West Nashville 1994, Green Hills-Midtown 1994) contribute nothing, since they were not located.

## Recommendation to the operator

The Joelton 2003 "Highland Rim escarpment" statement is the one candidate here specific and dated
enough to be worth a deliberate yes/no decision on whether to add it to P02's evidence; P02 is
otherwise thinly evidenced (3 documents, stopping in 1992) and this is an 11-years-later, independently
worded restatement of the same commitment. The others are offered as context for that decision and for
any future recurring-recommendation review, not as a package to accept wholesale.
