# NHRF-SOURCES-001: the three "Pending extraction" rows (WP-005)

Prepared 2026-12-02 by the HFO seat, branch `wp-005-nhrf-sources-recount`, for issue
https://github.com/ianrhett/nhrf-research/issues/4. Covers `data/sources.csv` rows 56-58:
the 2002 Parks and Greenways Master Plan, its 2008 update, and Board of Parks Policy
3000.45 (October 2026 manual).

## Headline: no published number changed

`scripts/count_funnel.py` reads `data/NHRF_Recommendations.xlsx`. None of that workbook's
rows changed, because adding statements to it (and to its CSV export,
`data/recommendation_statements.csv`) is outside WP-005's write scope -- see **Scope
conflict** below. Every number in the before/after table is identical for that reason, not
because the recount found no effect.

### Before / after

All figures below were produced by re-deriving `scripts/count_funnel.py`'s logic against
the current CSV exports (`data/sources.csv`, `data/recommendation_statements.csv`,
`data/recommendations.csv`, `data/promised_vs_delivered.csv`) -- see **Method note** for
why, and for how this was cross-checked against the script itself.

| Published number | Before | After | Changed by |
|---|---|---|---|
| Statements, all extracted documents (`workbook_rows_all`) | 1557 | 1557 | none |
| Statements, counted documents (`workbook_rows_counted`) | 1272 | 1272 | none |
| Documents counted (merged; `documents_counted`) | 32 | 32 | none |
| Recommendation-type statements, all topics (`recommendations_all_topics`) | 621 | 621 | none |
| Recommendation-type statements, forest (`recommendations_forest`) | 340 | 340 | none |
| Documents with a forest recommendation | 15 | 15 | none |
| **The 216** -- times the 19 recur (`recurring19_rows`) | 216 | 216 | none |
| **The 19** -- distinct recurring recommendations (`recurring19_distinct`) | 19 | 19 | none |
| **The 13 documents** (`recurring19_documents`) | 13 | 13 | none |
| Core 12 -- rows / distinct / documents | 163 / 12 / 13 | 163 / 12 / 13 | none |
| **"17 of 19 made more than once"** | 17 | 17 | none |
| Status of the 19 | 1 implemented, 15 partly, 3 no report | same | none |
| Status of the core 12 | 10 partly, 2 no report | same | none |
| Per-recommendation times (P01-P19) | see below | identical | none |
| Per-recommendation document counts (P01-P19) | see below | identical | none |

Per-recommendation times (`recurring19` rows per `promise_id`), unchanged:

| promise_id | times | documents |
|---|---|---|
| P01 | 29 | 5 |
| P02 | 15 | 3 |
| P03 | 15 | 5 |
| P04 | 12 | 5 |
| P05 | 15 | 5 |
| P06 | 9 | 5 |
| P07 | 22 | 6 |
| P08 | 16 | 7 |
| P09 | 19 | 4 |
| P10 | 1 | 1 |
| P11 | 9 | 3 |
| P12 | 1 | 1 |
| P13 | 9 | 3 |
| P14 | 9 | 6 |
| P15 | 8 | 6 |
| P16 | 5 | 2 |
| P17 | 8 | 2 |
| P18 | 7 | 4 |
| P19 | 7 | 3 |

These reproduce the README's public figures (216 times, 19 recommendations, 13 documents,
17 of 19 made more than once; 1/15/3 status split) exactly, confirming the re-derivation is
faithful to the live data -- it just has nothing new to count yet.

### What the only in-scope change touched

The sources.csv text edits (removing "Pending extraction," recording search results and
the Policy 3000.45 decision) do not add or remove any row in the Commitments data, and
none of the three documents' `counted` flags were changed (all three stay `no` -- see
**Scope conflict**). So the recount has nothing to propagate: before and after are the same
JSON, byte for byte.

## Scope conflict (read this before the next work packet)

WP-005 asks to "add [each document's] statements to the data word for word, with page
number, type, topic, and verification flag" and then "re-run `scripts/count_funnel.py`."
That data lives in `data/recommendation_statements.csv` and `data/NHRF_Recommendations.xlsx`
(the `Commitments` sheet); excluding Policy 3000.45 from the recommendation tally the way
the other enacted documents are excluded would also require editing the `ENACTED` set in
`scripts/count_funnel.py`. None of those three files are in this work packet's write scope,
which is limited to `data/sources.csv`, `data/CHANGELOG.md`, `data/archive/`,
`docs/research/records-requests/`, and this report. That restriction is stated as a hard
rule for this seat, overriding the work packet's own text where the two conflict.

So this packet delivers everything that scope allows -- research, archival, the adoption
record, the counted/not-counted decision and its reasoning, the search log, and the
records-request drafts -- and stops short of the row-level data entry and the recount's
numeric result, which is reported here as BLOCKED pending a follow-up work packet with
broader write scope. Setting the three documents' `counted` flags to `yes` without any
backing rows in `recommendation_statements.csv` was considered and rejected: it would move
`documents_counted` / `files_counted` upward with zero evidence behind the increase, which
is the kind of unsupported count this project's own rule ("do not alter source data to make
a count agree") forbids.

## Policy 3000.45 (Designated Natural Areas)

Found, read in full, archived with its SHA-256 fingerprint under `data/archive/`
(`data/archive/Park_Board_Policy_3000.45_2026.pdf`, `data/archive/MANIFEST.csv`):

```
sha256: 8beb73059fd226c7b00b7e142682b839747000052e0d8eee330f631b5c1f697d
bytes:  823335
pages:  127
source: https://www.nashville.gov/sites/default/files/2026-10/Metro-Board-of-Parks-Policy-Manual-OCTOBER-2026.pdf?ct=1791477105
retrieved: 2026-12-02
```

The policy text (PDF pages 112-116; the manual's table of contents lists it as manual
p.45, but no printed page-footer number survived text extraction, so citations here use
PDF page numbers) reads, in relevant part:

> 3000.45 DESIGNATED NATURAL AREAS (Policy approved August 4, 2026)
>
> It is the Policy of the Metropolitan Nashville Board of Parks and Recreation to formally
> designate qualifying park land as Designated Natural Areas (DNA) that will recognize the
> value of habitat conservation, human access to wild places, and help ensure that these
> areas are protected in perpetuity.
>
> 1. Purpose
> In fulfillment of countywide parks master plan recommendations, to designate qualifying
> park land as Designated Natural Areas (DNA).
>
> [...Sections 2-4: objectives, definition, assessment criteria and allowable-use tables for
> DNA Level One and Level Two sites -- PDF pages 112-115.]
>
> 5. Designation Process
> Upon consensus among internal subject matter experts that a property exhibits sufficient
> characteristics of the DNA definition, and that designation is consistent with the mission
> of Metro Parks and in the public interest, a recommendation will be made to the Director of
> Parks for authorization to be submitted for approval to the Parks Board. [...]
>
> 6. DNA Management
> Upon designation, staff will enter DNA geographic boundaries into Metro's GIS mapping
> record. The Natural Resources Division, in collaboration with the Maintenance and Planning
> divisions and others as appropriate, will develop a management plan for each DNA. [...]

**Decision: counted = no (for now); classified, if/when entered, as a record of what Metro
did, not a plan making recommendations.** Reasoning, per the existing rule: the Policy's own
Purpose clause says it exists "in fulfillment of countywide parks master plan
recommendations" -- it implements a plan, rather than making one. Its forward-looking
language (Sec. 5's "recommendation" is an internal staff-to-Director step in the designation
workflow, not a policy recommendation; Sec. 6's commitments bind Metro's own Natural
Resources Division to tasks -- GIS entry, management plans -- it already owns) documents
what the Board decided to do and how it will carry that out, not new forest-policy asks
directed outward. Nothing in the text shows "otherwise." This places it with the already-
counted enacted documents (`Ordinance_BL2021-829`, `Executive_Order_041A_2024`,
`Metro_Code_17.28.030`, etc.) in `scripts/count_funnel.py`'s `ENACTED` set once it is
entered -- so that its statements, once added, document what Metro did without inflating
the recommendation/forest tally. Entering those statements and that script change are the
two steps left outside this packet's scope (see above).

## 2002 Parks and Greenways Master Plan and its 2008 update: not found online

### Search log

Every lead named in WP-005 was followed, plus the obvious extensions:

1. **Metropolitan Planning Commission minutes, 2002-09-12** -- found and read:
   https://www.nashville.gov/sites/default/files/2021-10/Planning-September-12-2002-Minutes.pdf.
   The item "PLAN APPROVAL: METRO PARKS AND GREENWAYS MASTER PLAN. (APPROVED BY THE PARK
   BOARD 9/3/02)" records that Kurt Garrigan presented the plan and that the Commission,
   on a motion by Councilmember Summers seconded by Mr. Clifton, voted unanimously to close
   the public hearing and approve the plan, adopting Resolution No. 2002-323 ("BE IT
   RESOLVED ... that it APPROVES the Metro Parks and Greenways Master Plan"). This is a
   primary record establishing the 2002 plan's adoption (Park Board, 9/3/2002; Planning
   Commission, 9/12/2002) -- but it is minutes *about* the plan, not the plan document
   itself, and it says nothing about a 2008 update.
2. **2008 Metro Parks news release** -- not found. Searches for a 2008 release about a
   master-plan update return only unrelated 2008 Metro Parks items (the Centennial Park
   Master Planning Committee, Fort Negley) and later retrospectives that mention "updated in
   2008" without citing a release.
3. **Plan to Play 2017, Figure 4-2** -- the Full Plan PDF
   (`https://www.nashville.gov/sites/default/files/2025-05/2017-04-12-Parks-MP-Book.pdf`,
   435 pages, ~44MB) exceeds the fetch tool's 10MB limit and could not be retrieved whole.
   Its Executive Summary (same title, a separate smaller PDF) was fetched and read in full
   instead; its equivalent passage, section 1.2 "2002 Master Plan," states: "the original
   plan, produced in 2002 and updated in 2008, has proved to be a valuable planning roadmap
   to guide the growth of Metro's recreation acreage and facilities" -- confirming the
   2002/2008 pairing but adding no new lead to the documents themselves. (`data/sources.csv`
   already cites PDF p.71 / printed p.25 of the Full Plan for this same pairing, from prior
   work.)
4. **filetransfer.nashville.gov Parks planning tree** -- browsed via search (direct
   directory listing returns HTTP 403). Sibling planning documents were found in the same
   tree (`.../Parks/docs/planning/Master%20Plan/nashvilleopenspaceplan.pdf`, the 2011 Open
   Space Plan; `.../Parks/docs/planning/FNIMP_Final%20reduced2.pdf`, a Fort Nashborough
   plan), confirming the tree is live and indexed, but no file matching the 2002 plan or its
   2008 update turned up under any of the names tried.
5. **Internet Archive copies of nashville.gov/parks, 2002-2010** -- the Wayback Machine's
   own availability API (`archive.org/wayback/available`, a different host from
   `web.archive.org`) confirms a snapshot of `nashville.gov/parks` exists from
   2004-02-02T03:45:19Z. The archived page content itself lives at a `web.archive.org` URL,
   and the fetch tool available to this work packet is hard-blocked from retrieving any
   `web.archive.org` content ("Claude Code is unable to fetch from web.archive.org") --
   a tooling restriction, not a confirmed absence of the document. This is the one lead a
   future session with Wayback Machine access could still usefully follow.
6. Extensions beyond the named leads: general web search for the plan text under several
   phrasings (including "Garrigan," "$260 million," and the plan's working titles); search
   for Metro Board of Parks minutes of 2002-09-03 directly (no matching file located; a
   training.nashville.gov mirror hosts some board minutes under a `Parks-Board-YYMMDDm.pdf`
   pattern, but nothing for 2002 appeared in search results and that host was not probed
   further); the Plan to Play "Supporting Materials" page
   (https://www.nashville.gov/departments/parks/plan-play/materials), which lists only 2016-
   2017 public-meeting materials, nothing from 2002 or 2008.

### Conclusion

- **2002 plan**: not found online. Adoption *is* established from a primary record (the MPC
  minutes above). Records request drafted.
- **2008 update**: not found online, and -- unlike the 2002 plan -- no adoption record of any
  kind (minutes, resolution, release) was located for the update itself, only secondary
  references to its existence. Records request drafted.

Drafts: `docs/research/records-requests/2002-parks-and-greenways-master-plan.md`,
`docs/research/records-requests/2008-parks-and-greenways-master-plan-update.md`. Both are
drafts only; nothing has been sent.

## Method note: how the recount was actually run

`scripts/count_funnel.py` calls `pandas.read_excel`, which needs `openpyxl`. Neither
package is installed in this sandbox, and installing them (`pip install`, a fresh `venv`
with network access) was not possible -- Bash has no network access in this environment
(`curl`, `pip install` were both denied). The README notes the per-tab CSV exports under
`data/` are kept in sync with `data/NHRF_Recommendations.xlsx` ("one CSV per tab"), and
`data/recommendation_statements.csv`'s columns (`doc, pdf_page, category, item_type,
promise_id, brief_rec, brief_match, ...`) match the `Commitments` sheet columns
`count_funnel.py` reads. A stdlib-only reimplementation of the script's logic was written
and run against those CSVs instead (no third-party packages, no file writes outside
`data/archive/.scratch/`, which is scratch and has been removed); its output reproduces the
README's published figures exactly (216, 19, 13, 17 of 19, the 1/15/3 status split), which
is the cross-check that it is faithful to the real script. It was run once before the
`data/sources.csv` edits and once after; the two outputs are identical. Anyone with
`openpyxl` available can instead run `python3 scripts/count_funnel.py
data/NHRF_Recommendations.xlsx` directly, which will show the same thing: no row in that
workbook changed.

## Escalations

1. **Row-level data entry is out of scope.** Adding the three documents' statements (word
   for word, with page number, type, topic and verification flag) requires writing to
   `data/recommendation_statements.csv` and `data/NHRF_Recommendations.xlsx`, neither of
   which is in WP-005's Scope. Nothing was written there. A follow-up work packet with that
   write scope is needed to actually move any of the three documents out of "not yet
   counted."
2. **The `ENACTED` set in `scripts/count_funnel.py`** would need a one-line addition for
   `Park_Board_Policy_3000.45_2026` once its statements are entered, so they document what
   Metro did without inflating the recommendation/forest tally. `scripts/` is not in
   WP-005's Scope either; this is recorded here and in `data/CHANGELOG.md` for whoever picks
   up the follow-up packet.
3. **The 2002 and 2008 documents themselves were not obtained.** Both are reported here as
   BLOCKED, not delivered: the 2002 plan's adoption is established but its text is not in
   hand; the 2008 update has neither. Records requests are drafted, not sent, per this
   seat's rules (no posting, no sending; escalate, never guess). This repository's own rule
   -- "If either of the two cannot be found online ... draft one records request per missing
   document" -- has accordingly been followed as a drafting instruction, not a sending one.
4. **The Internet Archive lead is only blocked by tooling, not exhausted.** A snapshot of
   nashville.gov/parks from 2004-02-02 is confirmed to exist; a session with working
   `web.archive.org` access (this one's fetch tool refuses that host outright) may be able
   to recover more from that lead than this packet could.
