# Implementation evidence for the 19 recommendations

One entry per `promise_id` in `data/recommendations.csv`. Each entry names the actual
ordinance, resolution, budget line, Metro record or document that supports the `status`
and `what_was_done` text for that row, with enough identifying detail (document name,
bill or resolution number, date, page or budget line code) that another reader can find
the same record independently. This file does not change any `status` value or
`what_was_done` text; it only resolves the citation.

A citation of the form "pair N" refers to row N (column `pair`) of
`data/promised_vs_delivered.csv`, which carries the full promise document, page,
promised value and delivery assessment for that row. This file names the document and
page for each pair cited below so a reader does not have to open that CSV first.

Where no record was found, the entry says "no supporting record found" rather than
leaving a dangling citation. An absence finding (no record found) is not proof that no
such record exists; it reports what was searched and when, per the `what_was_done` text
for that row.

## P01: Keep building off steep slopes, and keep the slopes wooded

Status: Partly implemented.

- Subdivision Regulations Chapter 4 (Rural Character Subdivisions), adopted 2016,
  amended June 2024: protects slopes over 15% when land is subdivided in rural policy
  areas.
- BL2022-1121 (Metro Council ordinance, 2022): sends subdivisions on slopes of 20% or
  more to Conservation Development review (Metro Planning Commission minutes,
  2022-04-28, p. 18).
- Pair 21 (`data/promised_vs_delivered.csv`): NashvilleNext Vol. IV Actions, p. 69,
  action NR 1.1 #210, the 15%-slope hillside regulation target set for a start window
  of 1 to 3 years from 2015 adoption. Assessment: no status reported countywide; Metro
  Code 17.28.030 residential grading limits still start at 20%, read on Municode
  2026-10-22.
- No Council ordinance enacting a countywide 15% residential grading threshold was
  found in a search of Council titles read December 2, 2026.

## P02: Preserve the Highland Rim escarpment as a natural landscape

Status: Partly implemented.

- Resolution RS2025-1549 (Metro Council, adopted October 10, 2025; Legistar matter
  19659): recognizes the area as "Nashville's Highland Rim Forest." Recognition only;
  holds no boundary, rules or funding, and an effective date.
- FY2027 Capital Investment Budget line 24AD0001: a Highland Rim Forests master plan,
  budgeted since 2024, shown as not started with no line in the FY2027 Capital
  Spending Plan.
- No supporting record found for an ordinance naming or protecting the Highland Rim
  escarpment, in a search of Council titles read December 2, 2026.

## P03: Keep sewers and urban services out of rural Rim land

Status: Partly implemented.

- Metro Planning Commission minutes, 2016-05-26: adopts rural policies for parts of
  Whites Creek; minutes state NashvilleNext policy that sewer will not be extended
  into Rural areas.
- NashvilleNext Vol. II, Land Use, Transportation and Infrastructure, Policy 9.4.
- Metro Water Services Single Family Residential Development Guide 2026; Multifamily
  and Commercial Development Guide 2026; Introduction to Development Guides 2026: base
  sewer extensions on capacity, not rural policy.
- Metro Parcel Viewer, parcel 06900000100, and Metro ePermits, APN 06900000100 search
  (both read 2026-12-09); Metro ePermits record T2025010292 detail (read 2026-12-09);
  Metro Parcel Viewer, parcels 05800020000 and 06800001201 (read 2026-12-09): an
  industrial parcel on Ashland City Highway with completed water/sewer availability
  reviews (2023-2026), sewer capacity fee records, an active stormwater grading permit
  (2026042581), and a pending Water/Sewer Public Project Review for a planned 745-foot
  public sewer line across four parcels, last returned to the applicant in October
  2026.
- `verification/permits/2026-12-09-best-brands-parcel-06900000100.md`: this
  repository's record of that parcel and permit search, in scope.
- No Council ordinance naming this sewer line was found in a search read December 2,
  2026. The line is planned and under review, not built.

## P04: Keep rural land rural and low density

Status: Partly implemented.

- Metro Planning Commission minutes, 2016-04-28 (Resolution RS2016-104): adopts Rural
  Character Subdivision rules for T2 Rural Neighborhood policy areas.
- Subdivision Regulations section 4-1.2.
- BL2021-944, BL2021-954, BL2022-1646: three Metro Council rezonings to lower density,
  2021 to 2023.
- Nashville Open Space Plan 2011 (agricultural overlay district recommendation);
  NashvilleNext Vol. IV action 141 (agricultural zoning category recommendation).
- Council Ordinances Archive, 2015-2019: no adopted ordinance creating either the 2011
  agricultural overlay district or the 2015 agricultural zoning category was found in
  a search of Council titles read December 2, 2026.

## P05: Require conservation subdivisions that keep open space

Status: Partly implemented.

- BL2006-1046 (2006 bill, 50% open-space minimum): withdrawn in 2007.
- BL2022-1121 (2022, effective May 2022): adopts Conservation Development for
  qualifying subdivisions in R and RS zones; sets aside all natural areas at 20% of
  site or less, at least 20% of site above that.
- Pair 13 (`data/promised_vs_delivered.csv`): Nashville Open Space Plan 2011, p. 31, a
  33% open-space minimum recommendation. Assessment: not met.
- Pair 22 (`data/promised_vs_delivered.csv`): NashvilleNext Vol. IV Actions, p. 72, a
  50%-minimum open-space conservation-subdivision target. Assessment: no status
  reported.
- No Council record of a 50% or 33% open-space minimum being adopted was found in a
  search read December 2, 2026.

## P06: Protect existing trees on private land during development

Status: Partly implemented.

- BL2022-1122 (2022): requires a protection zone around each retained tree and
  replacement of permitted removals to meet a tree-density standard.
- BL2022-1409: a 2022 bill to require keeping a set share of existing canopy,
  withdrawn in March 2023.
- Pair 23 (`data/promised_vs_delivered.csv`): NashvilleNext Vol. IV Actions, p. 72, a
  tree-protection target. Assessment: partly met.
- No adopted ordinance requiring a set share of existing canopy be kept was found in a
  search of Council records read December 2, 2026.

## P07: Hold the county's tree canopy, including large forested tracts

Status: Partly implemented.

- Urban Tree Canopy Assessment 2023 (Metro Water Services): reports a net canopy gain
  of 5,247 acres countywide 2010-2021, and a net loss of just over 900 acres
  2016-2021; T2 Rural areas at 77% against a 65% goal.
- BL2021-972 (2021): creates a Metro canopy funding source.
- No adopted ordinance requiring that a set share of forest or canopy be kept on
  private land was found in a search of Council records read December 2, 2026.

## P08: Buy and protect natural land on and around the Rim

Status: Partly implemented.

- Resolution RS2025-1556 (Metro Council, adopted October 21, 2025; Legistar matter
  19714): Beaman Park grant application, approximately 308 acres.
- FY2027 Capital Investment Budget line 27DS0031: a $7 million Highland Rim easement
  project, with no line in the FY2027 Capital Spending Plan.
- Pair 2 (`data/promised_vs_delivered.csv`): Plan to Play 2017 Full Plan, p. 234, an
  estimated $534,362,411 market value to acquire recommended park land. Assessment:
  not yet due (2027 horizon); Metro allocations reported at $12.8 million since 2017.
- Pair 14 (`data/promised_vs_delivered.csv`): Nashville Open Space Plan 2011, p. 30, an
  acquisition-program recommendation. Assessment: not verified.
- Pair 18 (`data/promised_vs_delivered.csv`): Plan to Play 2017 Full Plan, p. 194, a
  Highland Rim acquisition target. Assessment: partly met.
- Pair 25 (`data/promised_vs_delivered.csv`): NashvilleNext Vol. IV Actions, p. 71, an
  ecologically valuable lands target. Assessment: no status reported.
- Metro protected 290 acres through easements in 2009 (Resolution RS2009-941, see P11
  below); Beaman Park grew by 568 acres in 2015; no record of the November 2026
  300-acre purchase option closing was found in records read for this entry.

## P09: Meet the conserved-land acreage goals

Status: Partly implemented.

- Plan to Play 2026 (Metro Parks): reports 568.78 acres acquired since 2017 and
  15,657 acres of park land as of July 2025; states the acreage acquired does not
  reach the level recommended for 2027 under the 2017 target.
- Pair 1 (`data/promised_vs_delivered.csv`): Plan to Play 2017 Full Plan, p. 27, a
  4,541-additional-acres-by-2026 target. Assessment: not yet due.
- Pairs 6, 7, 8 and 9 (`data/promised_vs_delivered.csv`): Nashville Open Space Plan
  2011, p. 11 and p. 17, targets of 3,000 acres public parkland, 22,000 acres total
  conservation, 3,000 acres private conservation and 10,000 acres floodplain.
  Assessment: no status reported for each.
- Pair 12 (`data/promised_vs_delivered.csv`): Nashville Open Space Plan 2011, p. 31, a
  No Net Loss policy. Assessment: not met.
- No Metro report tracking the 2011 goal of 22,000 newly conserved acres by 2035 was
  found in the Plan to Play 2026 documents and other records searched.

## P10: Keep the Open Space Fund replenished

Status: Partly implemented.

- Pair 19 (`data/promised_vs_delivered.csv`): Nashville Open Space Plan 2011, p. 31, a
  $5,000,000 Open Space Revolving Fund commitment. Assessment: no status reported;
  Finance's June 2026 report shows the fund's original $5 million line as fully spent.
- Finance June 2026 capital spending report: records $18 million moved to other
  capital lines in 2015, $2 million in 2021 and $1 million in 2025; 2018 Park Board
  minutes name the fund as paying for about 54 acres.
- No record of money added to the Open Space Fund was found in the spending plans and
  status reports searched.

## P11: Use conservation easements and transfer of development rights

Status: Partly implemented.

- Resolution RS2009-941 (Metro Council, 2009): approves conservation easements
  protecting 290 acres.
- BL2017-725 (2017): creates the Conservation Assistance Grant Fund, which can pay for
  interests in land.
- No Council title naming a grant awarded from the BL2017-725 fund was found; the $7
  million Highland Rim easement project (FY2027 CIB line 27DS0031) has no line in the
  FY2027 Capital Spending Plan; no transfer-of-development-rights program for natural
  land was found in a search of Council titles read December 2, 2026.

## P12: Join regional efforts to conserve upstream land

Status: No implementation reported.

- Pair 26 (`data/promised_vs_delivered.csv`): NashvilleNext Vol. IV Actions, p. 78,
  action NR 4.1 #148, a regional upstream-conservation action naming Cumberland
  Region Tomorrow, Nashville Area MPO, Cumberland River Compact, TDEC and adjacent
  counties, not a Metro department, as implementers. Assessment: no status reported.
- No Metro agreement or program for upstream or regional land conservation was found.
  This is a negative search finding, not proof that none exists; the named
  implementers are regional partners, not a Metro department, which bears on why no
  Metro record was found.

## P13: Designate and actively manage Metro's natural areas

Status: Partly implemented.

- Metro Park Board Policy 3000.45 (Designated Natural Areas policy), adopted August 4,
  2026.
- Park Board meeting, approving the first 14 designated sites, October 6, 2026 (per
  the September 1, 2026 agenda item carried to adoption).
- Pair 15 (`data/promised_vs_delivered.csv`): Plan to Play 2017 Full Plan, p. 40, a
  natural-area-designation target. Assessment: partly met.
- No adopted site management plans, target share of park land, or Council ordinance
  were found in Plan to Play 2026, Park Board minutes and agendas, and Council titles
  read for this entry; Plan to Play 2026 lists all three as future work.

## P14: Run a funded urban forestry program and keep canopy studies current

Status: Implemented.

- BL2021-829 (2021): tree protection on Metro properties; establishes urban forestry
  staffing.
- BL2021-972 (2021): creates a tree canopy funding source, capped at $2.5 million a
  year, subject to annual appropriation.
- BL2026-1287 (March 2026): removes the BL2021-972 fund's end date.
- 2026 Multi-Hazard Mitigation Plan (Metro, FEMA-approved, April 2026): reports a Metro
  Water Services urban forestry staff of seven, including five certified arborists,
  and a canopy assessment every five years.
- Urban Tree Canopy Assessment, completed December 2023: the most recent five-year
  canopy study.

## P15: Protect rare habitats and species (cedar glades, wetlands, aquatic habitat, invasive pests)

Status: Partly implemented.

- MS4 Annual Report, Metro Water Services (most recently read: FY19 report, December
  2019, and subsequent filings cited in the 2026 stormwater manual): documents
  no-disturb stream buffers and a 25-foot wetland buffer.
- BL2022-1122 wetland and cedar glade provisions (a 2022 ordinance requiring
  subdivisions and multifamily development on designated cedar glade land to make all
  reasonable effort to preserve it).
- No adopted rule for a Mill Creek crayfish overlay, in-county wetland mitigation, or
  a ban on private introduction of invasive species was found in the 2026 stormwater
  manual and Council titles searched, read December 2, 2026.

## P16: Protect scenic hills, vistas and roadside corridors

Status: Partly implemented.

- Major and Collector Street Plan: designates roads as Scenic; requires a scenic
  easement within 75 feet of centerline when land along them is subdivided.
- Subdivision Regulations section 3-10.5: scenic-view preservation in rural
  subdivision rules, adopted 2016.
- No inventory of hill sections with the greatest visual impact (requested in the 1981
  General Plan) was found in the plans and Council titles searched, read December 2,
  2026.

## P17: Site development around existing trees, land forms and natural features

Status: Partly implemented.

- BL2022-1122 (2022): binding tree surveys and root-zone protection requirements.
- BL2024-687 (2024): further site-development tree provisions.
- Compliance under both ordinances is measured by replacement density, not retention
  of the specific trees or land forms sited around; site-design guidance itself is not
  regulatory.

## P18: Assemble a connected system of protected natural areas and open space

Status: Partly implemented.

- Beaman Park expansion, 2015: grew by 568 acres (Metro Parks records).
- Park Board, October 6, 2026: approved the first 14 Designated Natural Areas under
  Policy 3000.45 (see P13 above).
- Davidson County Ecological Conservation Strategy, contract 6588720 (Metro Planning,
  in progress, expected fall 2027): will map natural systems across the county.
- No adopted countywide map of a system of public and private open space was found in
  the records read for this entry. Plan to Play 2026 describes land acquisition as
  reactive.

## P19: Broad goals to protect and invest in the natural environment

Status: Partly implemented.

This recommendation is a broad, aggregate goal. No single record establishes a status
for the goal as a whole; the `what_was_done` text for this row names specific actions
under other recommendations in this file as the partial progress toward it:

- The tree canopy funding source: BL2021-972 (see P07 and P14 above).
- The first 14 Designated Natural Areas: Park Board Policy 3000.45, approved sites
  October 6, 2026 (see P13 and P18 above).
- The 2022 conservation development rules: BL2022-1121 (see P05 above).
- NashvilleNext implementation page: lists one progress report, for 2016, and no
  report after it.
- No published result for the climate plan's green-space assessment, due FY2027, was
  found in a nashville.gov search on December 2, 2026.

## Provenance of this file

The implementation-side status and citations for all 19 rows above restate Metro's
own adopted-record citations already carried in `data/recommendations.csv`'s
`evidence` column, supplemented for P19 (whose `evidence` column carried no citation
beyond its own `promise_id`) by the same real records its `what_was_done` text names.
Two independent blind reviews (Fable, and a second independent Claude/Opus reviewer,
`verification/claude2-review/`) checked the **recommendation** side of this corpus (what
Metro's plans asked for) against hash-verified primary sources; both explicitly state
that the **implementation** side (the ordinances, resolutions, budget lines and Metro
records cited in this file) is the corpus's own assessment and was not independently
re-verified by either review. See `methodology/methodology.html`, section "How the
implementation status was determined," for the full recipe and for which review did
which part.
