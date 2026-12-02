#!/usr/bin/env python3
"""Check every one of the 216 counted records against its cited page in the original document.

No model judgment. For each record in verification/selected-216-ids.csv:
  1. download the source file named in sources/BUNNY-URLS.csv and require its
     sha256 to equal sources/MANIFEST.csv (and BUNNY-URLS.csv);
  2. read the cited pdf_page: pdftotext for text PDFs; the sha256-pinned OCR text
     published with the archive for the two scanned plans that have one (NEA 1973,
     General Plan 1980); tesseract OCR of the page for Concept 2010, which has none;
  3. look for the record's excerpt (data/recommendation_statements.csv) on that page.

Match levels, on text normalized to lowercase letters and digits:
  exact    the whole excerpt appears on the cited page as a contiguous string
  near     90% or more of the excerpt's word 3-grams appear on the cited page
           (absorbs OCR misreads and hyphenation)
  words    95% or more of the excerpt's distinct words appear on the cited page, not
           in order (tables, figures and multi-column pages, where text order breaks)
  partial  50% to 89% of 3-grams
  none     under 50%
An excerpt's "..." marks a cut: each part is matched on its own. Each page is read
three ways (pdftotext -layout, reading order, -raw; or two tesseract layouts) and the
best is kept. If the cited page is below "words", pages +/-2 are scanned and the best
page is reported.

Run from repo root (needs curl, pdftotext, pdftoppm, tesseract; downloads about 650 MB once):
  python3 scripts/check_216_pages.py [cache_dir]
Writes verification/page-check/page-check.csv and stats.json. Exits 1 if any source
fails its sha256 or any record is below "words" on its cited page.
"""
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "verification" / "page-check"
CACHE = Path(sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.gettempdir(), "nhrf-sources"))
OCR_SIDECAR = {  # scanned plans whose page-delimited OCR text is published, sha256-pinned, with the archive
    "General_Plan_1980_2000": "General_Plan_1980_2000 (OCR)",
    "NEA_1973_Natural_Environmental_Analysis": "NEA_1973_Natural_Environmental_Analysis (OCR)",
}
SELF_OCR = {"Concept_2010_General_Plan_1992"}  # image-only PDF, no published OCR text


def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def fetch(url, want_sha, name):
    CACHE.mkdir(parents=True, exist_ok=True)
    dest = CACHE / name
    if not dest.exists() or sha256(dest) != want_sha:
        subprocess.run(["curl", "-fsSL", "--retry", "3", "-o", str(dest), url], check=True)
    got = sha256(dest)
    return dest, got == want_sha, got


def norm(s):
    s = unicodedata.normalize("NFKC", s or "")
    s = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", s)  # join words hyphenated across lines
    return " ".join(re.findall(r"[a-z0-9]+", s.lower()))


def grams(ws, n=3):
    return [tuple(ws[i:i + n]) for i in range(len(ws) - n + 1)] or ([tuple(ws)] if ws else [])


def score_one(excerpt, page):
    e, p = norm(excerpt), norm(page)
    if not e:
        return "none", 0.0
    segs = [norm(x) for x in re.split(r"\.\.\.|\u2026", excerpt or "")]
    segs = [x for x in segs if len(x.split()) >= 3] or [e]
    if e in p or all(x in p for x in segs):
        return "exact", 1.0
    eg, pg = [g for x in segs for g in grams(x.split())], set(grams(p.split()))
    cov = round(sum(g in pg for g in eg) / len(eg), 3)
    if cov >= 0.9:
        return "near", cov
    ew, pw = set(e.split()), set(p.split())
    wcov = round(len(ew & pw) / len(ew), 3)
    if wcov >= 0.95:
        return "words", wcov
    return ("partial" if cov >= 0.5 else "none"), cov


RANK = {"exact": 4, "near": 3, "words": 2, "partial": 1, "none": 0}


def score(excerpt, texts):
    """Best match over the page's text extractions (layout and reading order)."""
    best = ("none", 0.0)
    for t in texts:
        r = score_one(excerpt, t)
        if (RANK[r[0]], r[1]) > (RANK[best[0]], best[1]):
            best = r
    return best


def split_sidecar(text):
    if "===== PAGE" in text:
        parts = re.split(r"=+\s*PAGE\s+(\d+)\s*=+", text)
        return {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    return {i + 1: t for i, t in enumerate(text.split("\f"))}


class Source:
    def __init__(self, doc, pdf, sidecar_pages):
        self.doc, self.pdf, self.sidecar, self.cache = doc, pdf, sidecar_pages, {}

    def page(self, n):
        if n in self.cache:
            return self.cache[n]
        if n < 1:
            return [""]
        if self.sidecar is not None:
            t = [self.sidecar.get(n, "")]
        elif self.doc in SELF_OCR:
            with tempfile.TemporaryDirectory() as td:
                subprocess.run(["pdftoppm", "-r", "300", "-f", str(n), "-l", str(n), "-png", str(self.pdf), f"{td}/p"], check=True, capture_output=True)
                pngs = sorted(Path(td).glob("p*.png"))
                t = [subprocess.run(["tesseract", str(pngs[0]), "-", "--psm", psm], capture_output=True, text=True).stdout if pngs else "" for psm in ("3", "4")]
        else:
            t = [subprocess.run(["pdftotext", *mode, "-f", str(n), "-l", str(n), str(self.pdf), "-"], capture_output=True, text=True).stdout
                 for mode in (["-layout"], [], ["-raw"])]
        self.cache[n] = t
        return t


def main():
    ids = read(ROOT / "verification" / "selected-216-ids.csv")
    corpus = read(ROOT / "data" / "recommendation_statements.csv")
    manifest = {r["doc"]: r for r in read(ROOT / "sources" / "MANIFEST.csv")}
    bunny = {r["doc"]: r for r in read(ROOT / "sources" / "BUNNY-URLS.csv") if r["doc"]}

    sources, src_rows, bad_sources = {}, [], []
    for doc in sorted({r["doc"] for r in ids}):
        b, m = bunny[doc], manifest[doc]
        if b["sha256"] != m["sha256"]:
            bad_sources.append(f"{doc}: BUNNY-URLS and MANIFEST sha256 differ")
        pdf, ok, got = fetch(b["bunny_url"], m["sha256"], f"{doc}.pdf")
        side, side_ok = None, ""
        if doc in OCR_SIDECAR:
            sb = bunny[OCR_SIDECAR[doc]]
            sp, side_ok, _ = fetch(sb["bunny_url"], sb["sha256"], f"{doc}.ocr.txt")
            side = split_sidecar(sp.read_text(encoding="utf-8", errors="replace"))
            if not side_ok:
                bad_sources.append(f"{doc}: OCR text sha256 mismatch")
        if not ok:
            bad_sources.append(f"{doc}: PDF sha256 {got} != manifest {m['sha256']}")
        method = "published OCR text" if doc in OCR_SIDECAR else "tesseract OCR of page" if doc in SELF_OCR else "pdftotext"
        src_rows.append({"doc": doc, "sha256": m["sha256"], "sha256_ok": ok, "ocr_text_sha256_ok": side_ok, "page_text_method": method, "bunny_url": b["bunny_url"]})
        sources[doc] = Source(doc, pdf, side)

    rows = []
    for r in ids:
        c = corpus[int(r["row_ordinal"])]
        assert c["doc"] == r["doc"] and str(c["pdf_page"]) == str(r["pdf_page"]), r["row_ordinal"]
        s, n = sources[r["doc"]], int(r["pdf_page"])
        level, cov = score(c["excerpt"], s.page(n))
        best_page, best_level, best_cov = n, level, cov
        if level not in ("exact", "near", "words"):
            for k in (n - 1, n + 1, n - 2, n + 2):
                lv, cv = score(c["excerpt"], s.page(k))
                if cv > best_cov:
                    best_page, best_level, best_cov = k, lv, cv
        rows.append({"record_id": r["row_ordinal"], "doc": r["doc"], "pdf_page": n, "group": r["promise_id"],
                     "item_type": r["item_type"], "page_text_method": src_rows[[x["doc"] for x in src_rows].index(r["doc"])]["page_text_method"],
                     "match_on_cited_page": level, "coverage_on_cited_page": cov,
                     "best_page": best_page if best_page != n else "", "best_page_match": best_level if best_page != n else "",
                     "excerpt": c["excerpt"]})

    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "page-check.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    with open(OUT / "sources-checked.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(src_rows[0]))
        w.writeheader()
        w.writerows(src_rows)
    below = [x["record_id"] for x in rows if x["match_on_cited_page"] not in ("exact", "near", "words")]
    stats = {
        "records": len(rows),
        "source_files": len(src_rows),
        "source_files_sha256_ok": sum(x["sha256_ok"] for x in src_rows),
        "source_problems": bad_sources,
        "match_on_cited_page": dict(Counter(x["match_on_cited_page"] for x in rows)),
        "by_method": {m: dict(Counter(x["match_on_cited_page"] for x in rows if x["page_text_method"] == m)) for m in sorted({x["page_text_method"] for x in rows})},
        "not_found_on_cited_page": below,
        "found_on_other_page": {x["record_id"]: [x["best_page"], x["best_page_match"]] for x in rows if x["best_page"] != ""},
    }
    (OUT / "stats.json").write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(stats, indent=2))
    sys.exit(1 if bad_sources or below else 0)


if __name__ == "__main__":
    main()
