# Front-to-back reading sample: four documents

Run 2026-12-02 by SO nhrf (chat session) on the operator's word ("Let's do a sample of 4 docs. Dealer's choice." then "make it happen and verify that it did"). Work order: `dispatch/WP-006.md`. This is a report only. No workbook row, data file, count or public page was changed.

## What was done

1. The four PDFs were downloaded from the addresses in `sources/BUNNY-URLS.csv` and their SHA-256 fingerprints matched that file.
2. Seven readers (Claude Opus, run as subagents of a Claude chat session, model alias `opus`) read every page in order. Three documents were read from the page text (`pdftotext`, one page at a time). The 1973 scan was read from page images (110 dpi), never from the saved OCR text.
3. Each reader was asked for every statement on forests, woodland, trees, tree canopy, open space, natural areas, steep slopes, hillsides, ridges or the conservation of land, word for word with its PDF page. Readers were not given the search-term list and were not given the workbook.
4. `scripts/full_read_compare.py` compared the readers' statements with the rows for the same document in `data/recommendation_statements.csv` (a match is one text containing the other, or 80% of the longer words in common).
5. The statements found only by the full read that ask for action (135) were given to one more Opus reader, calibrated on the 216 rows already counted, to say which would count as an instance of one of the 19 recurring recommendations. Nothing was added to the workbook.

## Result by document

| Document | Pages | Workbook rows | Workbook rows the full read also found | Workbook rows the full read did not return | Statements only the full read found | Of those, asking for action | Candidate instances of the 19 (high or medium confidence) | Candidate instances (low confidence) |
|---|---|---|---|---|---|---|---|---|
| 1973 Natural Environmental Analysis (scan, read from page images) | 162 | 99 | 97 | 2 | 705 | 54 | 9 | 6 |
| 2011 Nashville Open Space Plan | 34 | 49 | 47 | 2 | 170 | 46 | 9 | 5 |
| NashvilleNext Volume II: Natural Resources and Hazard Adaptation | 36 | 48 | 41 | 7 | 115 | 14 | 1 | 5 |
| 2009 Green Infrastructure Master Plan | 168 | 46 | 17 | 29 | 251 | 21 | 0 | 0 |
| Total | 400 | 242 | 202 | 40 | 1241 | 135 | 19 | 16 |

The workbook currently counts 56 instances of the 19 recurring recommendations in these four documents (56 in the three that are among the 13 counted documents, 0 in the Green Infrastructure Master Plan). The full read adds 19 candidates at high or medium confidence and 16 at low confidence. None is in the Green Infrastructure Master Plan, so this sample does not change the number of documents.

## Why the search did not produce the candidates

| Reason (the search rules in `scripts/find_candidates.py` applied to the sentence) | All 35 candidates | High or medium confidence |
|---|---|---|
| passes the search rules: flagged and left out in review, or split differently by the sentence splitter | 20 | 12 |
| no search term in the sentence | 11 | 6 |
| search term present but no promise word, number or core forest word | 2 | 0 |
| sentence-length limits (under 40 or over 700 characters) | 1 | 0 |
| passes the search rules as printed, but the saved OCR text for the page does not carry it (garbled OCR or layout) | 1 | 1 |

## The candidates

| Id | Document | PDF page | Would match | Confidence | Quote check | Quote |
|---|---|---|---|---|---|---|
| NEA-0008 | NEA_1973_Natural_Environmental_Analysis | 73 | P01 | high | consistent with saved OCR text | Topography - flat areas, especially flood plains, for row crops of seasonal nature (above high frequency floods), rolling areas up to 20 percent slope best suited for low density residential, recreation, and pasturage, steeper slopes should be kept in natural state. |
| Nas-0074 | Nashville_Open_Space_Plan_2011 | 23 | P18 | high | word for word on its page | Nashville must protect its interconnected natural land and water network. |
| NEA-0013 | NEA_1973_Natural_Environmental_Analysis | 76 | P01 | medium | consistent with saved OCR text | Cathey's and Leipers Formations Clayey, nodular, shaley, thin-bedded limestone, some phosphatic, fossiliferous Usually extremely shallow, rubbly and clayey Rim edge; valleys and hill areas in north and west central county, high hills in much of remaining county Steep hills to moderately rolling Very Rare No major problem except steep, jointed slopes Normally even May be quarried for certain limestone uses Rolling areas for residential development; septic percolation problems; steep slopes left natural; slopes 0% - 20% pasture 20+ 10-20 0-10 I II III |
| NEA-0014 | NEA_1973_Natural_Environmental_Analysis | 76 | P01 | medium | consistent with saved OCR text | Richmond Group Nodular, shaley, thin-bedded limestone, medium-bedded limestone, calcerous and argillaceous limestone, claystone, shale Normally thin, clayey, irregular Highland Rim escarpment and valley floors in west, north parts of county, higher hills within basin in west, north Steep slopes on rim and hills; also in some valley floors Rare No problem except where deep weathering of adjacent rocks on steep slopes Irregular Steep slopes left natural; gentle slopes and valleys for agriculture or residential 20+ 10-20 0-10 I II-III III-IV |
| NEA-0015 | NEA_1973_Natural_Environmental_Analysis | 77 | P01 | medium | consistent with saved OCR text | Silurian System Wayne-medium and evenly bedded limestone; calcerous shale with limestone interbeds; clayey limestone; siltsone; Brassfield-cherty and glauconitic Clayey, somewhat cherty, depth moderate to thin, irregular Valley floors at edge of highland rim and west portion of Harpeth Valley; present on higher hills in west and north areas of county Steep hills and narrow valleys and rolling to flat areas of Harpeth Valley Moderately common Steep slopes with moderately deep weathering present minor problems Highly irregular Laurel and Lego excellent general use limestone Steep slopes left natural except for quarries; valley for residential and agriculture 20+ 10-20 0-10 I II III |
| NEA-0016 | NEA_1973_Natural_Environmental_Analysis | 77 | P01 | medium | consistent with saved OCR text | Chattanooga Shale Formation Carbonaceous, black, highly laminated shale Extremely thin due to steepness of slope; usually covered by talus material Highland rim; and on high hills in basin Forms steep slopes None Steep slopes, slope failure critical; weathers to clayey mass Non-Commercial amounts of uranium and hydrocarbons Outcrop areas should be left undisturbed and natural 20+ I |
| NEA-0026 | NEA_1973_Natural_Environmental_Analysis | 129 | P18 | medium | check by eye against the page image | Certain areas within Davidson County are unique suggesting that they should remain unspoiled. |
| NEA-0027 | NEA_1973_Natural_Environmental_Analysis | 129 | P02 | medium | check by eye against the page image | One such area is the "Highland Rim Escarpment" where alternate patterns are suggested. |
| NEA-0028 | NEA_1973_Natural_Environmental_Analysis | 131 | P18 | medium | consistent with saved OCR text | While Nashville-Davidson County may not have spectacular scenic wonders found elsewhere, it has several unique areas which should be preserved. |
| NEA-0029 | NEA_1973_Natural_Environmental_Analysis | 131 | P15 | medium | consistent with saved OCR text | Another factor is rare or unusual natural environments which should be protected as examples of unique ecological areas. |
| Nas-0111 | NashvilleNext_Vol2_Natural_Resources_Hazard_Adaptation | 32 | P17 | medium | word for word on its page | This also means a development approach that integrates natural features into the design. |
| Nas-0056 | Nashville_Open_Space_Plan_2011 | 9 | P18 | medium | word for word on its page | Envisioned are large reserves of protected open space in each of the four corners of the county that serve as anchors for the open space network. |
| Nas-0062 | Nashville_Open_Space_Plan_2011 | 9 | P18 | medium | word for word on its page | Together, these resources should be connected. |
| Nas-0063 | Nashville_Open_Space_Plan_2011 | 9 | P18 | medium | word for word on its page | Gaps should be filled to link all of the four corners to each other and “pearls on the necklace” should be protected along stream corridors and greenways. |
| Nas-0081 | Nashville_Open_Space_Plan_2011 | 29 | P16 | medium | word for word on its page | Nashville needs to preserve the scenic and historic beauty that provides inspiration to musicians, artists, residents, and tourists. |
| Nas-0084 | Nashville_Open_Space_Plan_2011 | 30 | P14 | medium | word for word on its page | Integrate Metro department activities related to forest and water resource protection issues, specifically tree planting and maintenance, community parks and gardens, public works streetscape improvements and parks and greenways planning. |
| Nas-0088 | Nashville_Open_Space_Plan_2011 | 30 | P12 | medium | word for word on its page | Encourage Williamson County to adopt this Mill Creek Watershed overlay or similar regulations. |
| Nas-0094 | Nashville_Open_Space_Plan_2011 | 31 | P11 | medium | word for word on its page | Conservation organizations should prioritize large tracts and economically viable agricultural lands for purchases or donations of development rights. |
| Nas-0097 | Nashville_Open_Space_Plan_2011 | 32 | P16 | medium | word for word on its page | Complete a Scenic Resource Inventory through the Metropolitan Historic Zoning Commission and integrate into the existing historic site inventory. |
| NEA-0017 | NEA_1973_Natural_Environmental_Analysis | 77 | P01 | low | consistent with saved OCR text | Fort Payne Formation Unweathered-silica stone, siltstone, shale, minor crinoidal limestone Normally very deep chert, siliceous residue, shaley flakes, clay-may have highly irregular bedrock surface at depth Highland rim; and on high hills in basin Rim-rolling and flat; rim-escarpment-steep slopes, hills-steep slopes Caves rare, sinkholes may be common Deep weathering, extensive jointing - Steep slopes subject to failure when under cut or loaded May be irregular, but at considerable depth usually Chert for construction (road base, etc.) Flat areas excellent for residential development and intensive urban development, steep slopes dangerous for development; Fort Payne good acquifer 0-10 10-20 20+ III II I |
| NEA-0030 | NEA_1973_Natural_Environmental_Analysis | 132 | P19 | low | consistent with saved OCR text | As the community of Nashville-Davidson County changes, the most valued of both the urban and natural environments must be enhanced. |
| NEA-0031 | NEA_1973_Natural_Environmental_Analysis | 137 | P05 | low | consistent with saved OCR text | It must be cautioned, however, certain specific conditions must be achieved if cluster development should occur. |
| NEA-0037 | NEA_1973_Natural_Environmental_Analysis | 142 | P05 | low | consistent with saved OCR text | These areas should either develop as clusters upon those scattered sites which will accommodate urban development or as individual parcels that would be quite large. |
| NEA-0042 | NEA_1973_Natural_Environmental_Analysis | 144 | P16 | low | consistent with saved OCR text | Scenic quality within close proximity to the river merits careful conservation practices to safeguard its views. |
| NEA-0054 | NEA_1973_Natural_Environmental_Analysis | 151 | P19 | low | consistent with saved OCR text | With urbanization those natural features deemed in highest value should be sustained. |
| Nas-0104 | NashvilleNext_Vol2_Natural_Resources_Hazard_Adaptation | 16 | P08 | low | word for word on its page | Land in a more rural setting may simply need to be set aside for conservation, while land in downtown can be utilized for gathering spaces around plazas, green spaces, fountains, and other similar amenities. |
| Nas-0105 | NashvilleNext_Vol2_Natural_Resources_Hazard_Adaptation | 18 | P08 | low | word for word on its page | The plan recommends new opportunities for parks and open space in urban areas such as the creation of neighborhood parks and gardens as well as opportunities outside of the urban core such as conserving farms and forests and protecting river corridors. |
| Nas-0106 | NashvilleNext_Vol2_Natural_Resources_Hazard_Adaptation | 18 | P09 | low | word for word on its page | Goals focus on acquiring park space and protecting green space during the next 10 years. |
| Nas-0107 | NashvilleNext_Vol2_Natural_Resources_Hazard_Adaptation | 21 | P07 | low | word for word on its page | The recommended average tree canopy for urban areas is 40 to 50 percent per the American Forests group.5 |
| Nas-0110 | NashvilleNext_Vol2_Natural_Resources_Hazard_Adaptation | 31 | P19 | low | not an exact substring of the page text (rejoined across a caption, chart or page break) | It means a development approach that strategically locates new growth, utilizes appropriate building techniques, and preserves some areas as natural areas, serving an important function for the city. |
| Nas-0061 | Nashville_Open_Space_Plan_2011 | 9 | P07 | low | word for word on its page | A green, thriving urban core will have more parks and greenways, a revitalized riverfront with a network of open spaces, a substantial increase in tree canopy, and innovations such as green roofs and rain gardens that capture and filter stormwater. |
| Nas-0070 | Nashville_Open_Space_Plan_2011 | 17 | P19 | low | word for word on its page | While some of that land is not suitable for development, Nashville has the opportunity, if not the imperative, to consider and preserve the environmental, economic, and social benefits provided by the remaining green infrastructure through best management practices and responsible development. |
| Nas-0080 | Nashville_Open_Space_Plan_2011 | 27 | P18 | low | word for word on its page | Nashville should expedite development of an interconnected network of parks and greenways to promote active, healthy lifestyles, link residents to community open spaces, and provide alternatives to motor vehicle transportation. |
| Nas-0083 | Nashville_Open_Space_Plan_2011 | 30 | P08 | low | word for word on its page | This individual should coordinate with The Land Trust for Tennessee and other applicable private organizations on broader open space conservation eﬀorts. |
| Nas-0087 | Nashville_Open_Space_Plan_2011 | 30 | P15 | low | word for word on its page | Impervious surfaces, floodplains, wetlands and extreme slopes above 25% should not count against buﬀer width, with certain exceptions for existing development. |

## Tokens

The readers ran inside a Claude chat session, not through the API, so no dollars were billed and the split between input and output tokens was not reported. The figures are the total tokens each reader used.

| Document | Pages | Reader tokens | Tokens per page |
|---|---|---|---|
| 1973 Natural Environmental Analysis (scan, read from page images) | 162 | 1,026,325 | 6,335 |
| 2011 Nashville Open Space Plan | 34 | 150,846 | 4,436 |
| NashvilleNext Volume II: Natural Resources and Hazard Adaptation | 36 | 156,416 | 4,344 |
| 2009 Green Infrastructure Master Plan | 168 | 242,037 | 1,440 |
| Total | 400 | 1,575,624 | 3,939 |

The reader that classified the 135 statements used a further 149,713 tokens.

## Limits

- The readers were asked for every statement on the topics, including facts, map labels and table rows. The workbook is narrower. So "statements only the full read found" is not a count of errors in the workbook; the 135 that ask for action, and the candidates among them, are the figures that bear on the published counts.
- The comparison is by text overlap. A statement the workbook holds under different sentence boundaries can show as found only by the full read.
- The match to the 19 recurring recommendations is one model pass. Every candidate needs a person or a second reviewer to confirm it before any count changes.
- For the 1973 scan the readers transcribed from images. Quotes marked "check by eye" could not be confirmed against the saved OCR text and must be checked against the page image.
- The full read did not return every workbook row (see the table). A full read is a second net, not a replacement for the search.

## Files

- `raw/`: each reader's output (`.jsonl`) and its list of pages read (`.pages.txt`).
- `<document>__found_by_both.csv`, `<document>__full_read_only.csv`, `<document>__workbook_only.csv`: the three lists per document.
- `full_read_only_asks.jsonl` and `full_read_only_asks_classified.csv`: the 135 statements and their classification.
- `summary.json`: the counts above.
- `READER-PROMPT.md`: the instructions given to the readers.

## To rerun the comparison

```
python3 scripts/full_read_compare.py reviews/2026-12-02-full-read-sample/raw . <dir of per-page text> <NEA OCR text file> <output dir>
```

Per-page text is `pdftotext -f N -l N <pdf> <dir>/<doc>/pN.txt` for each page of each PDF.
