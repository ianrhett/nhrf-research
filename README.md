# Nashville Highland Rim Forest: the commitments research

Prepared by the Alliance to Conserve Nashville's Highland Rim Forest so that anyone can check or repeat the work.

Since 1973, Metro Nashville has made 19 forest recommendations 228 times, in 19 documents. Of the 19, one is classified implemented, 17 partly implemented, and 1 with no implementation reported in this review.

## What is here

| Folder | Contents |
|---|---|
| `one-pager/` | The script and template that build the one-page summary. The newest PDF here, `NHRF_Recommended_216_Times_v1.7.3.pdf` (November 2026), predates the second set of documents and shows an earlier count since retired (216 times in 13 documents); the template already carries the current figures, and a PDF rebuilt from it is a separate step. `v1.7.1` and `v1.7.2` are superseded versions, kept so existing links keep working |
| `data/` | `NHRF_Recommendations.xlsx`, the full workbook; one CSV per tab (`recommendation_statements.csv` is every quoted statement with page number; `recommendations.csv` is the 19 with status and evidence; `sources.csv` is every document with its URL and whether it is counted; `source_provenance.csv` adds, for every listed file, who published the copy we read, the retrieval date, the SHA-256 fingerprint, the archive copy and whether a copy is kept here); earlier versions in `versions/` |
| `sources/` | `MANIFEST.csv`: every source document with its official URL, SHA-256 fingerprint, page count and retrieval date. `BUNNY-URLS.csv`: archived copies of each file. Copies of sources that are small enough to keep in git. `text/`: the text of every source, one file per page (`text/<doc>/p0117.txt` is PDF page 117), so any reviewer can read the exact source text on GitHub; `text/INDEX.md` lists each document and any gaps. |
| `methodology/` | `methodology.html`, the method in plain language: the two sets of documents and how the second was joined, how statements were pulled and coded, the two-model check, how 1,322 statements became 19 recommendations made 228 times, how delivery was checked, the commands that reproduce each number, and where each source came from. Built by `build.py` from `methodology.tmpl.html` |
| `scripts/` | Every script used to extract, group, count and check. `count_funnel.py` produces every count; its output is `funnel.json`. |
| `reviews/` | Dated reviews, kept as written. `2026-12-14-community-plans-pre2015/` holds the second set: the reading notes, and in `SECOND-CORPUS/` both models' coding (`CODING.csv`) and quote checks (`LEDGER.csv`) |

## How to verify a number

1. Open `data/source_provenance.csv` and pick a document. Its `source_url` is the official Metro copy; `sha256` is the fingerprint of the file we read, `archive_copy_url` an archived copy with the same fingerprint, and `local_copy` the copy kept here, if any. Web pages have no fixed file and no fingerprint; the `notes` column says so.
2. Open `data/recommendation_statements.csv`, filter by that document, and read each quoted statement against the stated page.
3. Open `data/recommendation_statements.csv` and use its `promise_id` column to see which statements were grouped into which of the 19. `data/recommendations.csv` gives the status and evidence for each.
4. Reproduce every count, as below.

## How to reproduce every number

Needs Python 3 with pandas and openpyxl (`python3 -m pip install pandas openpyxl`); the second-set check also needs poppler's `pdftotext` and `pdfinfo`. Tested with Python 3.13, pandas 3.0.5 and openpyxl 3.1.5. From the repository root:

```
python3 scripts/count_funnel.py data/NHRF_Recommendations.xlsx > scripts/funnel.json
git diff --exit-code scripts/funnel.json        # nothing printed: every count reproduced
python3 scripts/promise_counts.py data            # per-recommendation table; 228 times and core 173
git diff --exit-code data/promise_counts.csv
python3 scripts/source_provenance.py --check      # rechecks the fingerprint of every source copy kept here
python3 scripts/second_corpus_add.py .            # rechecks the 50 second-set statements against their PDF pages
python3 methodology/build.py                      # stops if a figure on the page differs from funnel.json
git diff --exit-code methodology/methodology.html
```

`methodology/methodology.html` lists each figure with its key in `funnel.json`. The workbook's About tab uses an older rule (it counts files, and adds allocated money and enacted rules), so its totals differ; cite the figures in `funnel.json`.

## Rules we followed

- Only adopted plans and official final Metro documents are counted. Drafts, advisory reports and unenacted bills were read but excluded, and are listed as such.
- A document is counted once however many files it spans (NashvilleNext is one document, 17 files).
- Metro documents make recommendations. We do not call them promises.
- Every statement carries its page number and a verification flag (`verified`, `verified_ocr`, `verified_by_hand`).
- The 12 community plan adoption records (the second set) were coded by two different AI models working independently. A statement is grouped under one of the 19 only where both named the same one; three that stayed split are left out of the 19 (see the methodology).
- Source data is never changed to make a count agree; a disagreement is recorded instead.

Corrections: open an issue on this repository with the document, page and quoted text.
