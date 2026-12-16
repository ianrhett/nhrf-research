# Full front-to-back read of every stored source document

Date: 2026-12-02. Status: report only. No workbook row, data file, count, one-pager or page is changed by this branch.

## Why
The published counts come from a keyword search of each document followed by review (`scripts/find_candidates.py`). A four-document sample read front to back on 2026-12-02 found statements the search had not surfaced. This is the same read applied to every other stored document.

## What was read
- 46 documents, 5,445 PDF pages, in 81 reader jobs. Every assigned page is reported read (`scripts/full_read_verify.py`: 5,445 of 5,445, no malformed lines).
- 43 PDFs came from the stored copies and matched their SHA-256 fingerprints (`fetch.json`). Three were fetched from nashville.gov during this read and have no stored fingerprint to compare: the October 2026 Park Board policy manual, the Planning Commission minutes of 2008-08-14, and Subdivision Regulations Chapter 4.
- Text pages were read from `pdftotext` output in reading order. Pages with under 200 characters of extractable text, and the two scanned plans (1980 General Plan, Concept 2010), were read from page images at 110 dpi.
- Not read: the four documents of the earlier sample (see `reviews/2026-12-02-full-read-sample/` on the branch `wp-006-full-read-sample`), eleven sources that are web pages with no stored PDF (three Metro Code sections, three ordinances, two resolutions, one executive order, the Ecological Conservation Strategy page, one mayor's release), and the 2002 Parks and Greenways Master Plan and its 2008 update, of which no copy has been located.

## Who did what
- Reading: Claude Opus subagents, one per job, each given `READER-PROMPT.md` and nothing else. They were not given the search terms or any workbook row.
- Classification: Claude Opus subagents, two independent passes, each given `classify/PROMPT.md` and `classify/CALIBRATION.md`.
- Splitting, checking, comparing and this report: scripts in `scripts/full_read_*.py`, run and written up by Claude Fable 5.2.
- No person has reviewed any statement in this report.

## Comparison with the workbook
| | |
|---|---|
| Statements the readers extracted | 8,125 |
| Workbook rows for the same documents | 1,278 |
| Workbook rows the readers also returned | 953 |
| Workbook rows the readers did not return | 325 |
| Reader statements not in the workbook | 6,952 |
| Of those, statements that ask for action | 2,289 |

The readers were asked for statements about forests, trees, open space, natural areas, steep slopes and the conservation of land. The workbook also holds statements on other topics (floodplains, greenways, funding, sewers), so a workbook row the readers did not return is not by itself a reader miss. Nine of the rows not returned are among the 216 counted statements: four about sewers, two about rare species and invasive plants, three table rows. Per-document files are in `compare/`.

## Classification of the 2,289 new statements that ask for action
Two passes classified every statement against the 19 recommendations, with the 216 counted statements as examples. They agreed on 1,879 of 2,289 (82.1%; Cohen's kappa 0.74).

| Result | Statements |
|---|---|
| Both passes: matches none of the 19 | 1,054 |
| Both passes: same recommendation, counted document, the document speaking, both high or medium confidence | 330 |
| Same, with one pass at low confidence | 159 |
| Both passes: same recommendation, but not clearly the document speaking (public comment, speaker) | 198 |
| Both passes: same recommendation, document not counted | 117 |
| Both passes: same recommendation, enacted rule | 21 |
| One pass says a match, the other says none | 319 |
| Both say a match, different recommendations | 91 |

Of the 330 in the second row, 95 are in Planning Commission minutes, where the text is mostly draft regulation read into the record. The other 235 are in plans and reports, all of them documents already among the 13.

### The 235 candidates in plans and reports, by recommendation
| Recommendation | Counted today | Candidates |
|---|---|---|
| Keep building off steep slopes, and keep the slopes wooded (P01) | 29 | 11 |
| Preserve the Highland Rim escarpment as a natural landscape (P02) | 15 | 0 |
| Keep sewers and urban services out of rural Rim land (P03) | 15 | 2 |
| Keep rural land rural and low density (P04) | 12 | 5 |
| Require conservation subdivisions that keep open space (P05) | 15 | 18 |
| Protect existing trees on private land during development (P06) | 9 | 8 |
| Hold the county's tree canopy, including large forested tracts (P07) | 22 | 18 |
| Buy and protect natural land on and around the Rim (P08) | 16 | 6 |
| Meet the conserved-land acreage goals (P09) | 19 | 35 |
| Keep the Open Space Fund replenished (P10) | 1 | 0 |
| Use conservation easements and transfer of development rights (P11) | 9 | 1 |
| Join regional efforts to conserve upstream land (P12) | 1 | 0 |
| Designate and actively manage Metro's natural areas (P13) | 9 | 46 |
| Run a funded urban forestry program and keep canopy studies current (P14) | 9 | 28 |
| Protect rare habitats and species (cedar glades, wetlands, aquatic habitat, invasive pests) (P15) | 8 | 8 |
| Protect scenic hills, vistas and roadside corridors (P16) | 5 | 2 |
| Site development around existing trees, land forms and natural features (P17) | 8 | 25 |
| Assemble a connected system of protected natural areas and open space (P18) | 7 | 9 |
| Broad goals to protect and invest in the natural environment (P19) | 7 | 13 |

A word-overlap test (not a reading) flags 16 of the 235 as overlapping a statement already counted in the same file, and 61 as repeating another candidate.

## What this does and does not show
- The published 216 is an undercount of what a full reading finds. How large the corrected number is depends on rules not yet applied to these candidates: whether a sentence repeated inside one document counts once, whether table rows and list fragments count, and a person's review of each candidate.
- No candidate is in a document outside the 13, apart from the Planning Commission minutes.
- No candidate was found for "Preserve the Highland Rim escarpment as a natural landscape", "Keep the Open Space Fund replenished" or "Join regional efforts to conserve upstream land".
- The classification can only assign statements to the existing 19. It cannot show whether the new statements contain a recommendation that is not among the 19.
- The reader instructions do not name sewers, rural density or rare species, which three of the 19 concern. Statements on those subjects were returned only when they also touched the listed topics, so candidates for those three are likely undercounted.
- Quotes from text pages were checked by script against the page text (190 of the 235 are word for word on their page). Quotes read from page images have not been checked by eye.

## Files
- `jobs.json`, `READER-PROMPT.md`, `raw/`: the reader jobs, instructions and raw output.
- `compare/`: per-document comparison files, `summary.json`, `full_read_only_asks.jsonl`, `full_read_only_asks_classified_twice.csv`, `classification_summary.json`.
- `classify/`: the classifier instructions, the calibration file, both sets of batches and both sets of output.
