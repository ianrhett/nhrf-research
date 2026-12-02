#!/usr/bin/env python3
"""Compare front-to-back reader output for every document with the workbook rows for the same documents.
Extends full_read_compare.py (the four-document sample) to any number of documents.
Usage: full_read_compare_all.py <work_dir> <repo_dir> <review_dir>
<work_dir> holds out/<job>.jsonl, pages/<doc>/pN.txt, jobs.json and GP1980-2000_OCR.txt."""
import csv, json, os, re, sys, glob, collections
W, REPO, REV = sys.argv[1:4]
src = open(f'{REPO}/scripts/find_candidates.py', encoding='utf-8').read()
exec(src[src.index('TOPIC = '):src.index('n = lambda')], {'re': re}, globals())
Q = str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"', '–': '-', '—': '-', '\xa0': ' '})
def norm(s):
    s = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', s.translate(Q))
    return re.sub(r'\s+', ' ', s).strip().lower()
def words(s): return set(re.findall(r'[a-z]{4,}', s))
def same(a, b):
    if len(a) >= 25 and len(b) >= 25 and (a in b or b in a): return True
    wa, wb = words(a), words(b)
    return min(len(wa), len(wb)) >= 4 and len(wa & wb) / min(len(wa), len(wb)) >= 0.8
jobs = json.load(open(f'{W}/jobs.json'))
SCAN = {p['doc'] for j in jobs if j['kind'] == 'scan' for p in j['parts']}
IMG = {(m['doc'], m['page']) for j in jobs if j['kind'] == 'text' for m in j['images']}
OCR = {}
gp = f'{W}/GP1980-2000_OCR.txt'
if os.path.exists(gp):
    OCR['General_Plan_1980_2000'] = {int(m.group(1)): m.group(2) for m in re.finditer(r'===== PAGE (\d+) =====(.*?)(?====== PAGE \d+ =====|\Z)', open(gp, encoding='utf-8', errors='replace').read(), re.S)}
wb = collections.defaultdict(list)
for r in csv.DictReader(open(f'{REPO}/data/recommendation_statements.csv', encoding='utf-8')): wb[r['doc']].append(r)
ASK = {'recommendation', 'commitment', 'target', 'funding_estimate'}
def why(q, ocr_ok):
    if not (40 <= len(q) <= 700): return 'sentence-length limits (under 40 or over 700 characters)'
    if NOISE.search(q): return 'noise filter'
    if not TOPIC.search(q): return 'no search term in the sentence'
    if not (PROMISE.search(q) or NUMBER.search(q) or STRONG.search(q)): return 'search term present but no promise word, number or core forest word'
    if ocr_ok is False: return 'passes the search rules as printed, but the saved OCR text for the page does not carry it (garbled OCR or layout)'
    return 'passes the search rules: flagged and left out in review, or split differently by the sentence splitter'
items_by_doc = collections.defaultdict(list); bad_lines = 0
for f in sorted(glob.glob(f'{W}/out/*.jsonl')):
    for ln in open(f, encoding='utf-8', errors='replace'):
        ln = ln.strip()
        if not ln: continue
        try:
            it = json.loads(ln); it['page'] = int(it['page']); it['job'] = os.path.basename(f)[:-6]; items_by_doc[it['doc']].append(it)
        except Exception: bad_lines += 1
_pt = {}
def page_text(doc, p):
    if (doc, p) not in _pt:
        f = f'{W}/pages/{doc}/p{p}.txt'
        _pt[(doc, p)] = open(f, errors='replace').read() if os.path.exists(f) else ''
    return _pt[(doc, p)]
summary, asks = {}, []
os.makedirs(REV, exist_ok=True)
for doc in sorted(items_by_doc):
    items = items_by_doc[doc]; scan = doc in SCAN
    rows = wb.get(doc, []); rn = [norm(r['excerpt']) for r in rows]
    hit_rows, both, only, ver = set(), [], [], collections.Counter()
    for it in items:
        q = norm(str(it.get('quote', ''))); p = it['page']; ok = None
        if scan or (doc, p) in IMG:
            o = OCR.get(doc)
            if o:
                pt = norm(' '.join(o.get(x, '') for x in (p, p + 1))); wq = words(q)
                ok = (q in pt) or (len(wq) >= 3 and len(wq & words(pt)) / len(wq) >= 0.7)
                it['check'] = 'consistent with saved OCR text' if ok else 'check by eye against the page image'
            else:
                it['check'] = 'read from the page image: check by eye against the page image'
        else:
            pt = norm(' '.join(page_text(doc, x) for x in (p - 1, p, p + 1)))
            it['check'] = 'word for word on its page' if q in pt else 'not an exact substring of the page text (rejoined across a caption, chart or page break, or altered)'
        ver[it['check']] += 1
        m = [i for i, e in enumerate(rn) if same(q, e)]
        if m: hit_rows.update(m); it['workbook_rows'] = len(m); both.append(it)
        else:
            it['why_search_missed'] = why(str(it.get('quote', '')), ok if scan else None); only.append(it)
            if it.get('type') in ASK: asks.append(dict(id=f'FR-{len(asks)+1:05d}', doc=doc, page=p, type=it['type'], quote=it['quote'], check=it['check'], why_search_missed=it['why_search_missed']))
    miss_rows = [r for i, r in enumerate(rows) if i not in hit_rows]
    for name, data, cols in (('found_by_both', both, ['page', 'type', 'quote', 'check', 'workbook_rows']), ('full_read_only', only, ['page', 'type', 'quote', 'check', 'why_search_missed'])):
        with open(f'{REV}/{doc}__{name}.csv', 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore'); w.writeheader(); w.writerows(data)
    with open(f'{REV}/{doc}__workbook_only.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['pdf_page', 'item_type', 'category', 'promise_id', 'excerpt'], extrasaction='ignore'); w.writeheader(); w.writerows(miss_rows)
    summary[doc] = dict(workbook_rows=len(rows), workbook_rows_in_19=sum(1 for r in rows if r['promise_id'].strip()), reader_items=len(items), found_by_both=len(both), full_read_only=len(only),
        full_read_only_by_type=dict(collections.Counter(i.get('type') for i in only)), full_read_only_asks=sum(1 for i in only if i.get('type') in ASK),
        workbook_rows_matched=len(hit_rows), workbook_rows_not_returned=len(miss_rows), workbook_not_returned_in_19=sum(1 for r in miss_rows if r['promise_id'].strip()),
        quote_checks=dict(ver), why_missed=dict(collections.Counter(i['why_search_missed'] for i in only)))
read_docs = set(items_by_doc) | {p['doc'] for j in jobs for p in j['parts']}
tot = collections.Counter()
for d, s in summary.items():
    for k in ('workbook_rows', 'workbook_rows_in_19', 'reader_items', 'found_by_both', 'full_read_only', 'full_read_only_asks', 'workbook_rows_matched', 'workbook_rows_not_returned', 'workbook_not_returned_in_19'): tot[k] += s[k]
summary['_totals'] = dict(tot); summary['_bad_lines'] = bad_lines
summary['_workbook_docs_not_in_this_read'] = {d: len(r) for d, r in wb.items() if d not in read_docs}
json.dump(summary, open(f'{REV}/summary.json', 'w'), indent=1)
with open(f'{REV}/full_read_only_asks.jsonl', 'w', encoding='utf-8') as f:
    for a in asks: f.write(json.dumps(a, ensure_ascii=False) + '\n')
print(json.dumps(summary['_totals'])); print('bad lines', bad_lines, 'asks for classification', len(asks))
print('workbook docs not in this read:', summary['_workbook_docs_not_in_this_read'])
for d, s in summary.items():
    if not d.startswith('_'): print(f"{d[:55]:55} wb={s['workbook_rows']:>4} in19={s['workbook_rows_in_19']:>3} items={s['reader_items']:>5} both={s['found_by_both']:>4} wb_not_returned={s['workbook_rows_not_returned']:>4} (in19 {s['workbook_not_returned_in_19']}) new_asks={s['full_read_only_asks']:>4}")
