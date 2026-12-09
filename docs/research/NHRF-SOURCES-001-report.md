# NHRF-SOURCES-001: the 2002 Parks and Greenways Master Plan, its 2008 update, and Park Board Policy 3000.45

Prepared 2026-12-02, for issue https://github.com/ianrhett/nhrf-research/issues/4. This covers `data/sources.csv` rows 56 to 58, which were listed as "Pending extraction". It replaces an earlier version of this report that said the two plans could not be found and that the data could not be changed.

## Summary

- All three documents were found, archived with SHA-256 fingerprints, read page by page, and entered in the workbook: 79 statements in all (Policy 3000.45 and the rest of the manual: 17; the 2002 plan: 60; the 2008 update: 2). Every excerpt was checked word for word against its page by script, and again by a second extraction method.
- All three stay `counted = no`. No published number changes. The only value in `scripts/count_funnel.py` output that moves is `workbook_rows_all` (1,557 to 1,636), which counts every row in the workbook, counted or not.
- The Policy is added to the enacted rules in `scripts/count_funnel.py`, so if it is counted it adds documents and statements to the totals but no recommendations.
- Whether to count the 2002 plan or the 2008 update is a project decision. The tables below show what each choice would change.

## Before and after: published numbers

The numbers come from running `scripts/count_funnel.py` on the workbook on `main` and on this branch.

| Published number | Before | After | Changed by |
|---|---|---|---|
| Statements, all extracted documents (`workbook_rows_all`) | 1,557 | 1,636 | the 79 added statements (not counted) |
| Statements, counted documents | 1,272 | 1,272 | none |
| Documents counted (merged) | 32 | 32 | none |
| Recommendation-type statements, all topics | 621 | 621 | none |
| Recommendation-type statements, forest | 340 | 340 | none |
| Documents with a forest recommendation | 15 | 15 | none |
| **The 216** (times the 19 recur) | 216 | 216 | none |
| **The 19** (distinct recommendations) | 19 | 19 | none |
| **The 13 documents** | 13 | 13 | none |
| "17 of 19 made more than once" | 17 | 17 | none |
| Status of the 19 | 1 implemented, 15 partly, 3 none reported | same | none |
| Per-recommendation times and document counts (P01 to P19) | unchanged | unchanged | none |

## What each choice would change

These were run on temporary copies of the workbook with the `counted` flag changed in Sources, using the real script. Nothing from them is kept in the repository.

| Published number | Now | Policy counted as an enacted rule | 2002 plan counted | 2008 update counted | All three counted |
|---|---|---|---|---|---|
| Statements in counted documents | 1272 | 1289 | 1332 | 1274 | 1351 |
| Document files counted | 49 | 50 | 50 | 50 | 52 |
| Documents counted (merged) | 32 | 33 | 33 | 33 | 35 |
| Recommendation-type statements, all topics | 621 | 621 | 664 | 623 | 666 |
| Recommendation-type statements, forest | 340 | 340 | 375 | 342 | 377 |
| Documents with a forest recommendation | 15 | 15 | 16 | 16 | 17 |
| **The 216**: times the 19 recur | 216 | 216 | 241 | 217 | 242 |
| **The 19**: distinct recommendations | 19 | 19 | 19 | 19 | 19 |
| **The 13 documents** | 13 | 13 | 14 | 14 | 15 |
| Core 12: statements | 163 | 163 | 174 | 163 | 174 |
| Core 12: documents | 13 | 13 | 14 | 13 | 14 |
| **Made more than once**, of 19 | 17 of 19 | 17 of 19 | 18 of 19 | 17 of 19 | 18 of 19 |
| Status of the 19 (1 implemented, 15 partly, 3 none reported) | same | same | same | same | same |

Per-recommendation times and document counts that change (all other recommendations stay the same in every column; counting the Policy changes none, because it is an enacted rule):

| Recommendation | Now (times / documents) | 2002 plan counted | 2008 update counted |
|---|---|---|---|
| P05 Require conservation subdivisions that keep open space | 15 / 5 | 17 / 6 | no change |
| P08 Buy and protect natural land on and around the Rim | 16 / 7 | 18 / 8 | no change |
| P09 Meet the conserved-land acreage goals | 19 / 4 | 23 / 5 | no change |
| P11 Use conservation easements and transfer of development rights | 9 / 3 | 11 / 4 | no change |
| P12 Join regional efforts to conserve upstream land | 1 / 1 | 2 / 2 | no change |
| P13 Designate and actively manage Metro's natural areas | 9 / 3 | 15 / 4 | no change |
| P15 Protect rare habitats and species (cedar glades, wetlands, aquatic habitat, invasive pests) | 8 / 6 | 9 / 7 | no change |
| P17 Site development around existing trees, land forms and natural features | 8 / 2 | 10 / 3 | no change |
| P18 Assemble a connected system of protected natural areas and open space | 7 / 4 | 9 / 5 | no change |
| P19 Broad goals to protect and invest in the natural environment | 7 / 3 | 10 / 4 (all three: 11 / 5) | 8 / 4 |

The 2002 plan's 60 statements, 43 of them recommendation-type (recommendation, commitment, target or funding estimate), reach the 19 as follows. The statements behind each change are the ones listed here; the 2008 update's one tagged statement is its mission slide. Policy statements are listed for completeness: they are enacted-rule rows, so they do not enter the counts.

| Recommendation | Statements added (document and page: what it says) |
|---|---|
| P05 Require conservation subdivisions that keep open space | 2002 plan Chapter 4 p37: Advocate Conservation Development and educate Codes, Planning, Public Works and Water Services staff; 2002 plan Chapter 4 p37: Advocate changing development ordinances to permit Conservation Development |
| P08 Buy and protect natural land on and around the Rim | 2002 plan Chapter 4 p27: Mechanisms to capitalize on unique or limited land acquisition opportunities; 2002 plan Chapter 4 p35: Actively seek to protect the highest priority parcels |
| P09 Meet the conserved-land acreage goals | Policy 76: No net loss of open space in Metro Parks after 2012 (per the 2011 Open Space Plan); 2002 plan Summary p3: Minimum 17.5 acres of parkland per 1,000 residents; 2002 plan Summary p4: Add 2,000 acres of new parkland; 2002 plan Chapter 4 p43: Additional parkland acquisition cost over ten years; 2002 plan Chapter 4 p43: Parkland acquisition necessary to meet the recommended level of service |
| P11 Use conservation easements and transfer of development rights | 2002 plan Chapter 4 p35: Partner with land trusts to secure conservation easements on high priority sites; 2002 plan Chapter 4 p37-38: Explore transfer of development rights and purchase of development rights for sensitive lands |
| P12 Join regional efforts to conserve upstream land | 2002 plan Chapter 4 p35-36: Multi-county habitat and water quality protection programs for shared watersheds |
| P13 Designate and actively manage Metro's natural areas | Policy 112: Board policy to formally designate qualifying park land as Designated Natural Areas, protected in perpetuity; Policy 116: Management plan for each Designated Natural Area; 2002 plan Chapter 4 p30: Establish a Designated Natural Areas Program; 2002 plan Chapter 4 p30: Natural Areas Program Committee appointed by the Director; 2002 plan Chapter 4 p31: Identify sites worthy of natural area designation, inventory them and write management plans; 2002 plan Chapter 4 p31: Potential natural areas: Warner Parks, Beaman Park, Peeler Park, Bells Bend, Shelby Bottoms; 2002 plan Chapter 4 p31: Seek natural area designation for habitats and other state and federal recognition; 2002 plan Chapter 4 p31: Assign staff to oversee resource management of designated natural areas |
| P15 Protect rare habitats and species (cedar glades, wetlands, aquatic habitat, invasive pests) | 2002 plan Chapter 4 p36: Preserve ecologically unique areas such as the Cedar Glades |
| P17 Site development around existing trees, land forms and natural features | 2002 plan Chapter 4 p36: Park development plans sensitive to the function of natural systems; 2002 plan Appendix A p48: Limit soil disturbance, grading and clearing for trail routes |
| P18 Assemble a connected system of protected natural areas and open space | 2002 plan Chapter 4 p35: Goal 6: network of public and private open space complementing the public parks and greenways; 2002 plan Chapter 4 p35: Identify and preserve open space to protect natural, cultural and historic resources |
| P19 Broad goals to protect and invest in the natural environment | 2002 plan Chapter 1 p1: Master Plan to guide the system and help protect natural and cultural resources and open spaces countywide; 2002 plan Chapter 4 p1: Mission: a network of parks and greenways that preserves and protects the region’s natural resources; 2002 plan Chapter 4 p1: Vision: parks and greenways system helps protect sensitive natural resources; 2008 update 3: Master Plan mission: network of parks and greenways that preserves and protects natural resources |

How to read the choices:

- **Policy counted as an enacted rule.** One more document and 17 more statements counted. No recommendation count moves.
- **2002 plan counted.** The 216 becomes 241, the 13 documents become 14, and "17 of 19 made more than once" becomes 18 of 19 because the 2002 plan's one upstream-watershed action (Chapter 4 p35-36) gives P12 a second time. The 2002 plan is also the earliest document for P09, P11 and P12 (2002 instead of 2011 or 2015); it does not change the earliest year for the 19 as a whole (1973).
- **2008 update counted.** One more statement (its mission slide) reaches P19. The 216 becomes 217 and the 13 documents become 14.
- **All three.** The 216 becomes 242, the documents 15, and "more than once" stays 18 of 19.

The groupings are judgments and are flagged in the `notes` column of each row where they are close calls: for example Chapter 4 Action 3.4.2 and Action 6.1.3 (P08), Action 6.1.7 (P12, regional watershed work with neighboring counties) and the mission and vision statements (P19). A statement left without a recommendation tag is listed below.

## What was read

| Document | Where it came from | Pages read | Statements entered |
|---|---|---|---|
| Park Board Policy Manual, October 2026 | https://www.nashville.gov/sites/default/files/2026-10/Metro-Board-of-Parks-Policy-Manual-OCTOBER-2026.pdf?ct=1791477105 | all 127 | 17 |
| Parks and Greenways Master Plan (2002), 11 text parts | Internet Archive captures (2010-05-28) of `nashville.gov/parks/pdfs/master/` (Intro, Summary, Contents, Chapter_1 to Chapter_5, Appendix_A to Appendix_C) | all 198 PDF pages (the title and contents pages were read as images) | 60 |
| Parks and Greenways Master Plan (2002), 11 map sheets | same place, `fig01_mp.pdf` to `fig11_mp.pdf` | all 11 | none (labels and legends only) |
| 2008 Master Plan Update | Internet Archive capture (2012-11-17) of `nashville.gov/parks/docs/masterplan/MasterPlanUpdateJuly2008.pdf` | all 32 slides (images checked) | 2 |

Fingerprints are in `data/archive/MANIFEST.csv` and `sources/MANIFEST.csv`. The 2002 text parts and the 2008 deck are stored in `data/archive/`. The map sheets are not stored; their fingerprints and URLs are in `sources/MANIFEST.csv`.

**Policy 3000.45.** Policy 3000.45 is PDF pages 112 to 116 (manual page P.45). The manual's other policies were read for statements on the project's subjects; the ones entered are the Board's land powers (PDF page 7), the acquisition and disposition committee and the line "As per the 2011 Open Space Plan there should be no net loss of open Space in Metro Parks after 2012" (PDF page 76, Policy 3000.25), and the rule that public art should generally not require removing trees (PDF page 107). The tables of allowable development and uses on PDF pages 114 and 115 were not entered, because their cells are not statements.

**2002 plan.** Chapter 4 holds the actions: Objective 3.4 (acquiring land), Objective 3.5 (a Designated Natural Areas program, which Plan to Play 2017 later says was never carried out), and Goal 6 (regional open space, conservation easements, land trusts, conservation development, transfer of development rights). Chapter 2 and Chapter 3 supply a few baselines and public-comment findings. Chapter 5 (operating budget), Appendix B (golf pricing) and Appendix C (a LEED checklist copied from the U.S. Green Building Council) hold nothing on the project's subjects. Appendix A (design guidelines) gives two statements. The acreage targets in the Executive Summary (2,000 acres of new parkland, a minimum 17.5 acres per 1,000 residents) are tagged P09. Where a source states the same quantity two ways the notes say so: the greenway system is "nearly 200 miles" in the Executive Summary (page 4) and 210 miles in Chapter 4 (page 43).

**2008 update.** A 32-slide presentation: system overview, benchmark charts, level-of-service tables, maps, completed projects, public comments, price indexes and recommendations. Only the mission slide and the recommendation to start Phase II (an Open Space Preservation Initiative and an Acquisition Strategy) are statements on the project's subjects. The completed-projects slide is a list of names and was not entered.

## Adoption

- **2002 plan.** Metropolitan Planning Commission minutes of September 12, 2002 (https://www.nashville.gov/sites/default/files/2021-10/Planning-September-12-2002-Minutes.pdf): the item "PLAN APPROVAL: METRO PARKS AND GREENWAYS MASTER PLAN. (APPROVED BY THE PARK BOARD 9/3/02)" records a unanimous vote to approve the plan, Resolution No. 2002-323. This is the primary record. A Metro Parks news release of February 17, 2008, reposted on a public blog (https://vivian-29.blogspot.com/2008/02/news-release.html, secondary), says the plan "was adopted by the Metro Parks Board in November 2002", and the plan's cover reads "November 2002". The two dates are recorded as they stand and not reconciled; the draft records request below asks for the Board minutes.
- **2008 update.** Metro's archived Master Plan page (https://web.archive.org/web/20110222202650/http://www.nashville.gov/parks/about/facilitydev/master_plan.asp): "The update was accepted by the Park Board in July 2008." No Board minutes have been read, so the day and the vote are not known.
- **Policy 3000.45.** The policy text itself gives the approval date, August 4, 2026.

## Policy 3000.45: counted or not

Held out of the counts for now, as the other two. If it is counted it is treated as an enacted rule, with Ordinance BL2021-829, Executive Order 41 (Amended) and Metro Code 17.28.030. Its Purpose clause, "In fulfillment of countywide parks master plan recommendations, to designate qualifying park land as Designated Natural Areas (DNA)", says it carries out earlier plans. Its forward-looking sentences (staff will inventory candidate sites, enter boundaries in Metro's GIS, and write a management plan for each Designated Natural Area; the Parks Board approves designation and any de-listing) bind Metro Parks to its own tasks. Nothing in the text asks others to act. That is the existing rule: an adopted policy is a record of what Metro did unless its text shows otherwise.

## Statements left without a recommendation tag

Close calls, left blank because the same-ask test was not clearly met: 2002 plan Chapter 4 Objective 3.4 and Action 3.4.5 (system and criteria for acquiring land), Action 3.5.5 (designate the natural resource manager), Action 6.1.1 (habitat survey), 6.1.2 (prioritize areas for protection), 6.1.5 (land bank), 6.1.8 and 6.1.9 (stormwater manual and buffers), Objective 6.3 and Action 6.3.9 (private open space and developer incentives), Appendix A p44 (natural corridors left in their natural state); Policy 3000.45 Objective C (adopt policies that protect natural areas), the assessment inventory and the Purpose clause. The mission and vision statements are tagged P19 on the view that they are the same kind of broad goal as the statements already there.

Excluded as off the project's subjects: cemetery rules on trees and shrubs (PDF pages 122 to 125), Warner Parks special-events rules, the Bells Bend camping rules, memorial and donation lists, and the golf, community-center and facility chapters of the 2002 plan.

## Where the documents were looked for

1. **Plan to Play 2017 (Full Plan).** Cited for the 2002 and 2008 pairing; it was too large for the first search and was not read again for this report. The line about the natural areas program uses the statement already in the workbook (PDF p230).
2. **Metropolitan Planning Commission minutes, September 12, 2002:** found and read (see Adoption).
3. **2008 news release:** found as the blog repost above (dated February 17, 2008); read.
4. **Internet Archive captures of nashville.gov/parks:** the first search could not open `web.archive.org`. A second pass did, and found Metro's own plan files (captured 2010-05-28), the July 2008 update (captured 2012-11-17) and the Master Plan pages (2009 and 2011 captures). These are the sources used here.
5. **Current nashville.gov and filetransfer.nashville.gov planning pages:** neither document was found there. The folder listing is closed (HTTP 403), so this is a search result, not proof that they are absent.

Two more 2008 files on the same Metro pages (a February 2008 presentation and a comments compilation) were downloaded for context and were not used or archived.

## Records request

One draft is in `docs/research/records-requests/park-board-minutes-2002-plan-approval-and-2008-update-acceptance.md`. It asks the Board for the minutes that record approval of the 2002 plan and acceptance of the 2008 update. It is a draft and has not been sent. It replaces the two earlier drafts, which asked for the plan texts that are now in hand.

## Method and checks

- `scripts/parks_plans_policy_add.py` holds the 79 rows. It compares each excerpt with the text of its stated PDF page (both pages where a sentence runs over a break). The comparison changes whitespace only and accepts a hyphen at a line break kept or dropped; quotation marks and all other characters must match exactly. It stops without writing if any excerpt misses, repeats, or if a Sources row is already counted.
- A second check, written separately and using a different text extraction (`pdftotext -layout`, and raw order for the slides), found no miss. One policy sentence reads "in to Metro's GIS mapping record" as printed; the page image was checked.
- The workbook changed in two tabs only: Commitments (79 rows added at the end, formats copied from the row above) and Sources (the three rows). `recommendation_statements.csv` and `sources.csv` carry the same rows and values.
- Four other Sources rows already differ between the workbook and `sources.csv` (the repo-copy notes for the four 2026 budget documents; the CSV has the newer text). This is older than this work and was left alone.
- Scripts that read `pdf_page` as text are unaffected by values such as "Chapter 4 p31". `scripts/compare_wpc2.py` converts `pdf_page` to a number but only for the 216 rows of its fixed baseline, none of which is new. `scripts/cover_sheet.py` counts a source as pending only if its reason starts with "Pending extraction"; the three rows no longer do, so if the About tab is rebuilt it will list them with the background documents.
