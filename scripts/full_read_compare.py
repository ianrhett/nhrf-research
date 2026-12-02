#!/usr/bin/env python3
"""Compare front-to-back reader output with the workbook rows for the same documents.
Usage: full_read_compare.py <reader_out_dir> <repo_dir> <page_text_dir> <nea_ocr_txt> <review_dir>"""
import csv, json, os, re, sys, glob, collections
OUT, REPO, TXT, OCR, REV = sys.argv[1:6]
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
DOCS = {'NEA_1973_Natural_Environmental_Analysis': 'NEA__*.jsonl', 'Nashville_Open_Space_Plan_2011': 'Nashville_Open_Space_Plan_2011.jsonl',
        'NashvilleNext_Vol2_Natural_Resources_Hazard_Adaptation': 'NashvilleNext_Vol2_*.jsonl', 'Green_Infrastructure_Master_Plan_2009': 'Green_Infrastructure_*.jsonl'}
ocr = {int(m.group(1)): m.group(2) for m in re.finditer(r'===== PAGE (\d+) =====(.*?)(?====== PAGE \d+ =====|\Z)', open(OCR, encoding='utf-8', errors='replace').read(), re.S)}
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
summary, asks = {}, []
os.makedirs(REV, exist_ok=True)
for doc, pat in DOCS.items():
    items = []
    for f in sorted(glob.glob(f'{OUT}/{pat}')):
        for ln in open(f, encoding='utf-8'):
            ln = ln.strip()
            if ln:
                try: items.append(json.loads(ln))
                except Exception: summary.setdefault('bad_lines', []).append(f)
    scan = doc.startswith('NEA')
    rows = wb[doc]; rn = [norm(r['excerpt']) for r in rows]
    hit_rows, both, only, ver = set(), [], [], collections.Counter()
    for it in items:
        q = norm(str(it.get('quote', ''))); p = int(it.get('page') or 0)
        if scan:
            pt = norm(' '.join(ocr.get(x, '') for x in (p, p + 1))); wq = words(q)
            ok = (q in pt) or (len(wq) >= 3 and len(wq & words(pt)) / len(wq) >= 0.7)
            it['check'] = 'consistent with saved OCR text' if ok else 'check by eye against the page image'
        else:
            pt = norm(' '.join(open(f'{TXT}/{doc}/p{x}.txt', errors='replace').read() if os.path.exists(f'{TXT}/{doc}/p{x}.txt') else '' for x in (p, p + 1)))
            ok = q in pt
            it['check'] = 'word for word on its page' if ok else 'not an exact substring of the page text (rejoined across a caption, chart or page break)'
        ver[it['check']] += 1
        m = [i for i, e in enumerate(rn) if same(q, e)]
        if m: hit_rows.update(m); it['workbook_rows'] = len(m); both.append(it)
        else:
            it['why_search_missed'] = why(str(it.get('quote', '')), ok if scan else None); only.append(it)
            if it.get('type') in ASK: asks.append(dict(id=f'{doc[:3]}-{len(asks)+1:04d}', doc=doc, page=p, type=it['type'], quote=it['quote'], check=it['check'], why_search_missed=it['why_search_missed']))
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
json.dump(summary, open(f'{REV}/summary.json', 'w'), indent=1)
with open(f'{REV}/full_read_only_asks.jsonl', 'w', encoding='utf-8') as f:
    for a in asks: f.write(json.dumps(a, ensure_ascii=False) + '\n')
for d, s in summary.items():
    if isinstance(s, dict): print(d, json.dumps({k: v for k, v in s.items()}, indent=0).replace('\n', ' '))
print('asks for classification:', len(asks))
