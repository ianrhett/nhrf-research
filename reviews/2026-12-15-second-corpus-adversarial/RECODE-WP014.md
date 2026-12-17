# WP-014: Recode of rows 4 and 12, blind dual-model check

This folder's first review (`README.md`, `PROMPT.md`, `SOL-REVIEW.md`, `ADJUDICATION.md`, committed
Dec 15 on `review-2026-12-15-second-corpus-adversarial`, PR #38) found that both models doubted the P18
assignment on row 4 (Bordeaux-Whites Creek 1997 Update, p.16) and the P01 assignment on row 12 (West
Nashville 2009 Update, p.15), but that review did not change any data or propose a replacement code. This
note is WP-014's recode of those two rows: each row's own words checked again, blind, against the 19
recommendation definitions in `data/recommendations.csv`, by two separately-run models who were not shown
the row's current code, the other model's answer, or the prior review's verdicts.

Rows 1, 2, 7, 8, 9 and 10 are untouched by this WP, per the work packet's rule.

## Row 4: Bordeaux-Whites Creek Subarea 3 Plan: 1997 Update, p.16

Excerpt (full page context in `../../sources/Bordeaux_WhitesCreek_Subarea3_1997Update_1998-04-16_sha256-3c2e0e532b79.pdf`,
under the heading "Minor adjustments recommended in the updated plan:"):

> Area 4 - is the floodplain of Whites Creek. The updated plan recommends the application of Natural
> Conservation to the floodplain of Whites Creek. It is a significant floodplain, and this application is
> similar to the steps we have taken to preserve other significant floodplains throughout the county.

**Model 1 (Claude Sonnet 5, this work packet's executor):** none of the 19 fits well. The excerpt names a
floodplain designation action, not steep slopes (P01), the escarpment (P02), a land purchase or easement
(P08, P11), a connected open-space system (P18, since the sentence never speaks of connecting this
floodplain to other protected land), or any other of the 19 by its own words. Closest candidates
considered and rejected: P18 (no connection language), P08 (no purchase or easement, only a zoning
designation).

**Model 2 (independent run, blind):** **P13** (Designate and actively manage Metro's natural areas). Its
reasoning: the excerpt's own language is a designation action ("the application of Natural Conservation to
the floodplain"), compared to "the steps we have taken to preserve other significant floodplains throughout
the county," which reads as a recurring designation policy. It found P01, P07 and P15 too specific for
excerpt language that names no slopes, canopy or species.

**Result: disagreement.** Model 1 says none of the 19 fits; model 2 says P13. Per the work packet's rule,
a disagreement leaves the row's data unchanged. Row 4 stays coded P18, as published, pending the
operator's ruling on which of "none" or P13 is right, or whether P18 should stand after all.

## Row 12: West Nashville Community Plan: 2009 Update, p.15

Excerpt (full page context in `../../sources/WestNashville_Subarea7_2009Update_2009-07-23_sha256-be18ab36ef09.pdf`,
under the heading "Open Space and Conservation Community Character Policies"):

> The Conservation Policies encourage the preservation of undeveloped environmentally sensitive areas, and
> the remediation of environmentally sensitive areas that have been disturbed.

**Model 1 (Claude Sonnet 5):** **P19** (Broad goals to protect and invest in the natural environment). The
sentence names no slope, escarpment, easement, acreage target, canopy program or species. It states a
general preserve-and-remediate goal, which is what P19 covers and no narrower code does.

**Model 2 (independent run, blind):** **P19**. Same reasoning: no specific mechanism, geography or metric
in the sentence itself; "environmentally sensitive areas" and "remediation" are general terms that fit
P19's broad-goals language and not any narrower of the 19.

**Result: agreement.** Both models independently reached P19. Row 12 is recoded from P01 to P19 in
`data/promise_groups.csv`, `data/recommendation_statements.csv` and `data/NHRF_Recommendations.xlsx`
(Commitments row for this excerpt, and the Recommendations rows for P01 and P19).

## Effect on the count

- Total times (228) and total documents (19) are unchanged; row 12 is still one of the 19 recurring
  recommendations, only its P-code moved.
- P01: 33 times in 8 documents becomes 32 times in 7 documents (West Nashville Community Plan: 2009 Update
  drops out of P01; it had no other P01-tagged statement).
- P19: 7 times in 3 documents becomes 8 times in 4 documents (West Nashville Community Plan: 2009 Update
  is new to P19).
- Core (P01-P12) total: 173 times in 18 documents becomes 172 times in 17 documents, since P19 is a
  Supporting recommendation, not Core.
- Row 4's count (P18) is unchanged, since the two models disagreed on a replacement.
- `scripts/funnel.json` is updated to match: `per_recommendation.P01`, `per_recommendation.P19`,
  `core12_rows` and `core12_documents`. No other field in that file changes.
- `data/recommendations.csv` and `data/promise_counts.csv` times/documents columns for P01 and P19 are
  updated to match. First and last years for both recommendations are unchanged (2009 was not an extreme
  value in either range).
- The one-pager PDF and `methodology/methodology.html` are not reprinted here. Any figure that cites P01's
  or P19's times, documents, or the core-12 totals needs the reprint the operator holds per the
  NHRF-228-RELEASE order.
