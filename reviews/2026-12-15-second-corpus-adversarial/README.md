# Adversarial review of the 12 second-corpus rows (Dec 15, 2026)

The first corpus had an independent adversarial review on Nov 20, 2026 (`../2026-11-20/ONE-PAGER-FACT-CHECK.md`). The 12 rows added in #35 had a two-model blind coding check but no adversarial review of the result. This folder is that review.

- `PROMPT.md`: what model 2 (ChatGPT) was given, with the eight cited page images (highlighted shots of the source pages in `../../sources/`).
- `SOL-REVIEW.md`: model 2's review, as returned.
- `ADJUDICATION.md`: model 1's (Claude's) read of each row model 2 called WRONG.

No count in `data/` is changed by this folder. Any change waits on the operator.

## Result

| Row | Record | Counted as | Model 2 | Model 1 |
|---|---|---|---|---|
| 4 | Bordeaux-Whites Creek 1997 Update, p.16 | P18 | WRONG | Agrees the fit to P18 is poor |
| 9 | Bellevue 1996 Update, p.24 | P01 | WRONG | Holds under the statement-counting rule |
| 10 | Joelton 2003 Update, p.3 | P04 | WRONG | Holds under the statement-counting rule |
| 12 | West Nashville 2009 Update, p.15 | P01 | WRONG | Agrees the excerpt does not name slopes |

Model 2 also called rows 1, 2, 7 and 8 DOUBTFUL and rows 3, 5, 6 and 11 HOLDS. It found every excerpt on its page, with one page attribution issue (row 10 runs onto p.4).

Rows 9 and 10 raise the counting-unit question (a coded statement versus an independent recommendation). The Nov 20 review raised the same question for the first corpus; the published method counts coded statements. Rows 4 and 12 are assignment disputes, now split between the models.
