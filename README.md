# Nashville Highland Rim Forest: the commitments research

Prepared by the Alliance to Conserve Nashville's Highland Rim Forest so that anyone can check or repeat the work.

Since 1973, Metro Nashville has made 19 forest recommendations 228 times, in 19 documents. Of the 19, one is classified implemented, 17 partly implemented, and 1 with no implementation reported in this review.

## What is here

| Folder | Contents |
|---|---|
| `one-pager/` | `NHRF_Recommended_216_Times_v1.7.3.pdf`, the one-page summary of record (November 2026), with the script and template that build it. `v1.7.1` and `v1.7.2` are superseded versions, kept so existing links keep working |
| `data/` | `NHRF_Recommendations.xlsx`, the full workbook; one CSV per tab (`recommendation_statements.csv` is every quoted statement with page number; `recommendations.csv` is the 19 with status and evidence; `sources.csv` is every document with its URL and whether it is counted); earlier versions in `versions/` |
| `sources/` | `MANIFEST.csv`: every source document with its official URL, SHA-256 fingerprint, page count and retrieval date. `BUNNY-URLS.csv`: archived copies of each file. Copies of sources that are small enough to keep in git. `text/`: the text of every source, one file per page (`text/<doc>/p0117.txt` is PDF page 117), so any reviewer can read the exact source text on GitHub; `text/INDEX.md` lists each document and any gaps. |
| `methodology/` | `methodology.html`, the method in plain language: how 1,322 statements became 19 recommendations made 228 times, and how delivery was checked |
| `scripts/` | Every script used to extract, group, count and check. `count_funnel.py` produces every count; its output is `funnel.json`. |

## How to verify a number

1. Open `data/sources.csv` and pick a document. Its `source_url` is the official Metro copy; `sources/MANIFEST.csv` has the fingerprint of the file we read.
2. Open `data/recommendation_statements.csv`, filter by that document, and read each quoted statement against the stated page.
3. Open `data/recommendation_statements.csv` and use its `promise_id` column to see which statements were grouped into which of the 19. `data/recommendations.csv` gives the status and evidence for each.
4. Run `python3 scripts/count_funnel.py` against `data/NHRF_Recommendations.xlsx` to reproduce `scripts/funnel.json`.

## Rules we followed

- Only adopted plans and official final Metro documents are counted. Drafts, advisory reports and unenacted bills were read but excluded, and are listed as such.
- A document is counted once however many files it spans (NashvilleNext is one document, 17 files).
- Metro documents make recommendations. We do not call them promises.
- Every statement carries its page number and a verification flag (`verified`, `verified_ocr`, `verified_by_hand`).

Corrections: open an issue on this repository with the document, page and quoted text.

### December 2026 status update

The opening summary and `scripts/funnel.json` describe the historical workbook.
Run `python3 scripts/site_status.py` from the repository root to reproduce the
website tally from the Recommendations CSV and [dated changes](data/status_changes.csv).
The script reports both sets of totals and every decision. It stops if a prior
status differs. These are the Alliance's recorded judgments, not new evidence
extracted by the script. The site shows 1 implemented, 17 partly implemented and
1 with no implementation reported.
