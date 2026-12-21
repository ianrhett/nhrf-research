# Policy brief tags for the 12 second-corpus rows (2026-12-15)

Brief: the Alliance's 2026 ECS policy brief, 21 recommendations (R1 to R21), as published at https://nashvillehighlandrimforest.org/policybrief/. The first corpus tags (`data/brief_tags.csv`) use R01 to R19 with the same numbering; R20 and R21 were never tagged in the first corpus.

Method: Claude and ChatGPT tagged the 12 rows blind and independently from `PROMPT.md` (same text to both). A tag goes into `data/brief_tags.csv` only where both models agree.

Result:
- Both agree, tagged R07 partial: rows 1559, 1564, 1571, 1576, 1585.
- Both agree, no brief recommendation: rows 1575, 1577, 1579, 1599, 1600.
- Split, left untagged: 1565 (Claude R18 partial, ChatGPT none), 1576 (Claude also R01 partial, ChatGPT R07 only), 1605 (Claude R07 partial, ChatGPT none).

`data/brief_rec_counts.csv` is not regenerated here, so no published figure changes.

Operator ruling, 2026-12-21 ("All your picks"): the three splits are settled with no added tag. Row 1565 (Bellevue 2011, connecting open space areas): none. Row 1576 (Joelton 2003, hillsides and escarpment): R07 partial only, as both models agreed. Row 1605 (West Nashville 2009, conservation policies): none. Applied with `brief_tags_apply.py --write` and `brief_counts.py` in the same change as the November rulings.
