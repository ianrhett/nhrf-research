#!/usr/bin/env python3
import json, os, subprocess, sys, csv, hashlib, statistics
from concurrent.futures import ThreadPoolExecutor
W, REPO = sys.argv[1], sys.argv[2]
docs = json.load(open(f'{W}/prep.json'))
EXTRA = {'Park_Board_Policy_3000.45_2026': 'https://www.nashville.gov/sites/default/files/2026-10/Metro-Board-of-Parks-Policy-Manual-OCTOBER-2026.pdf',
         'MPC_Minutes_2008-08-14': 'https://www.nashville.gov/sites/default/files/2021-09/080814m.pdf',
         'Subdivision_Regulations_Chapter_4_2024': 'https://www.nashville.gov/sites/default/files/2024-08/Subdivision-Regulations-Chapter-4-240627.pdf'}
src = {r['doc']: r for r in csv.DictReader(open(f'{REPO}/data/sources.csv', encoding='utf-8'))}
extra_log = []
for d, u in EXTRA.items():
    dst = f'{W}/pdf/{d}.pdf'
    if not os.path.exists(dst):
        p = subprocess.run(['curl', '-sS', '-L', '--fail', '--max-time', '120', '-A', 'Mozilla/5.0', '-o', dst, u], capture_output=True, text=True)
        if p.returncode or not open(dst, 'rb').read(5).startswith(b'%PDF'):
            if os.path.exists(dst): os.remove(dst)
            extra_log.append(f'{d}: not fetched ({p.stderr.strip()[:100]})'); continue
    pi = subprocess.run(['pdfinfo', dst], capture_output=True, text=True).stdout
    n = [int(l.split()[1]) for l in pi.splitlines() if l.startswith('Pages:')][0]
    pd = f'{W}/pages/{d}'; os.makedirs(pd, exist_ok=True); chars = []
    for p in range(1, n + 1):
        subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), dst, f'{pd}/p{p}.txt'], capture_output=True)
        chars.append(len(' '.join(open(f'{pd}/p{p}.txt', errors='replace').read().split())))
    docs.append(dict(doc=d, counted=src[d]['counted'], pages=n, path=dst, chars=chars, median_chars=statistics.median(chars),
                     low_text_pages=[i + 1 for i, c in enumerate(chars) if c < 200], sha256=hashlib.sha256(open(dst, 'rb').read()).hexdigest(), sha_ok=None, status='ok (fetched from nashville.gov this session; no stored fingerprint)'))
    extra_log.append(f'{d}: fetched, {n} pages')
BUDGET = {'FY26_Report_on_Council_Requests_2025', 'FY27_Report_on_Council_Requests_2026', 'CIB_FY2027_FY2032_Adopted', 'Council_CIB_Prioritization_FY2027'}
def tier(e):
    if e['doc'] in BUDGET: return 'C'
    return 'A' if e['counted'] == 'yes' else 'B'
def render(args):
    e, p = args; od = f"{W}/img/{e['doc']}"; os.makedirs(od, exist_ok=True); out = f'{od}/p{p:03d}'
    if not os.path.exists(out + '.jpg'):
        subprocess.run(['pdftoppm', '-r', '110', '-gray', '-jpeg', '-f', str(p), '-l', str(p), '-singlefile', e['path'], out], capture_output=True)
    return out + '.jpg'
todo = []
for e in docs:
    e['tier'] = tier(e); e['scan'] = e['median_chars'] < 200
    for p in (range(1, e['pages'] + 1) if e['scan'] else e['low_text_pages']): todo.append((e, p))
with ThreadPoolExecutor(8) as ex: list(ex.map(render, todo))
jobs = []
def new_job(t, kind): jobs.append(dict(tier=t, kind=kind, parts=[], chars=0, npages=0, images=[])); return jobs[-1]
for t in 'ABC':
    cap = 400000 if t == 'C' else 240000
    pcap = 150 if t == 'C' else 80
    cur = None
    for e in [x for x in docs if x['tier'] == t and not x['scan']]:
        d = e['doc']; bd = f'{W}/bundles/{d}'; os.makedirs(bd, exist_ok=True)
        p = 1
        while p <= e['pages']:
            q = p; c = 0
            while q <= e['pages'] and q - p < 20 and (c + e['chars'][q - 1] <= 120000 or q == p): c += e['chars'][q - 1]; q += 1
            f = f'{bd}/{d}__p{p:03d}-{q - 1:03d}.txt'
            with open(f, 'w', encoding='utf-8') as o:
                for x in range(p, q):
                    o.write(f'\n===== DOC {d} PAGE {x} =====\n'); o.write(open(f'{W}/pages/{d}/p{x}.txt', errors='replace').read())
            if cur is None or cur['chars'] + c > cap or cur['npages'] + (q - p) > pcap: cur = new_job(t, 'text')
            cur['parts'].append(dict(doc=d, first=p, last=q - 1, file=f)); cur['chars'] += c; cur['npages'] += q - p
            cur['images'] += [dict(doc=d, page=x, file=f'{W}/img/{d}/p{x:03d}.jpg') for x in range(p, q) if x in e['low_text_pages']]
            p = q
for e in [x for x in docs if x['scan']]:
    for p in range(1, e['pages'] + 1, 30):
        j = new_job(e['tier'], 'scan'); q = min(p + 29, e['pages'])
        j['parts'].append(dict(doc=e['doc'], first=p, last=q)); j['npages'] = q - p + 1
        j['images'] = [dict(doc=e['doc'], page=x, file=f"{W}/img/{e['doc']}/p{x:03d}.jpg") for x in range(p, q + 1)]
BASE = open(f'{W}/scripts/reader_base.txt', encoding='utf-8').read()
os.makedirs(f'{W}/jobs', exist_ok=True); os.makedirs(f'{W}/out', exist_ok=True)
jobs.sort(key=lambda j: (j['tier'], j['kind'] != 'text'))
for i, j in enumerate(jobs, 1):
    j['id'] = f"{j['tier']}{i:03d}"; os.makedirs(f"{W}/scratch/{j['id']}", exist_ok=True)
    L = [BASE, '', '## Your assignment', f"Job id: {j['id']}", '']
    if j['kind'] == 'text':
        L.append('Text files to read, in this order. Each page starts with a marker line "===== DOC <doc> PAGE <n> =====". Use the doc and page from the marker for each item.')
        L += [f"- {p['file']}" for p in j['parts']]
        if j['images']:
            L += ['', 'These pages have little or no extractable text (maps, figures, scanned inserts). Open each image with the Read tool and extract from what is printed on it, by the same rules. Add "legible": false to an item if any word of its quote was hard to read.']
            L += [f"- doc {m['doc']} page {m['page']}: {m['file']}" for m in j['images']]
    else:
        p = j['parts'][0]
        L.append(f"This document is a scan with no text layer. Read it from page images, one image per PDF page, in order, with the Read tool. doc = {p['doc']}, pages {p['first']} to {p['last']}. Add \"legible\": false to an item if any word of its quote was hard to read.")
        L += [f"- page {m['page']}: {m['file']}" for m in j['images']]
    L += ['', '## Output',
          f"- Items file: {W}/out/{j['id']}.jsonl , one JSON object per line with keys doc, page, quote, type (and legible where it applies).",
          f"- Pages file: {W}/out/{j['id']}.pages.txt , one line per page you finished reading in full, as <doc><TAB><page>.",
          '- Work through the files in order. After EACH text file (or each 10 page images) append that batch of items to the items file and its pages to the pages file before going on, so nothing is lost. Append, never rewrite.',
          f"- Scratch folder for anything else you need: {W}/scratch/{j['id']}/ . Do not write anywhere else.",
          f"- When every page is done, append the line DONE to {W}/out/{j['id']}.pages.txt and reply with exactly one line: DONE {j['id']} items=<number of items> pages=<number of pages read>. No other text."]
    open(f"{W}/jobs/{j['id']}.md", 'w', encoding='utf-8').write('\n'.join(L) + '\n')
json.dump(jobs, open(f'{W}/jobs.json', 'w'), indent=1); json.dump(docs, open(f'{W}/docs.json', 'w'))
print('\n'.join(extra_log))
import collections
c = collections.Counter((j['tier'], j['kind']) for j in jobs); print(dict(c), 'jobs', len(jobs))
for t in 'ABC': print(t, 'pages', sum(j['npages'] for j in jobs if j['tier'] == t), 'chars', sum(j['chars'] for j in jobs if j['tier'] == t), 'images', sum(len(j['images']) for j in jobs if j['tier'] == t))
print(' '.join(f"{j['id']}:{j['npages']}" for j in jobs))
