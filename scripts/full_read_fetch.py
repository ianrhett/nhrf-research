#!/usr/bin/env python3
import csv, hashlib, os, subprocess, sys, json
REPO, OUT = sys.argv[1], sys.argv[2]
SAMPLE = {'NEA_1973_Natural_Environmental_Analysis', 'Nashville_Open_Space_Plan_2011',
          'NashvilleNext_Vol2_Natural_Resources_Hazard_Adaptation', 'Green_Infrastructure_Master_Plan_2009'}
LOCAL = {'FY26_Report_on_Council_Requests_2025': 'FY26_CouncilRequests_CIB.pdf',
         'FY27_Report_on_Council_Requests_2026': 'FY27_CIB_CouncilRequests_C.pdf',
         'CIB_FY2027_FY2032_Adopted': 'FY27_CIB_Adopted.pdf',
         'Council_CIB_Prioritization_FY2027': 'FY27_Council_PriorityReport.pdf'}
man = {r['doc']: r for r in csv.DictReader(open(f'{REPO}/sources/MANIFEST.csv', encoding='utf-8'))}
bun = {}
for r in csv.DictReader(open(f'{REPO}/sources/BUNNY-URLS.csv', encoding='utf-8')):
    if r['doc'] and r['local_path'].lower().endswith('.pdf'):
        bun[r['doc']] = r
res = []
for r in csv.DictReader(open(f'{REPO}/data/sources.csv', encoding='utf-8')):
    d = r['doc']
    if not d or d in ('Total',) or d.startswith(('All figures', 'Round 2')) or d in SAMPLE:
        continue
    e = dict(doc=d, counted=r['counted'], listed_pages=r['pdf_pages'], status='', sha_ok=None, pages=None, path='')
    dst = f'{OUT}/{d}.pdf'
    want = None
    if d in LOCAL:
        src = f'{REPO}/sources/{LOCAL[d]}'
        if os.path.exists(src):
            subprocess.run(['cp', src, dst]); want = (man.get(d) or {}).get('sha256')
        else:
            e['status'] = 'gap: repo copy missing'
    elif d in bun:
        want = bun[d]['sha256']
        if not os.path.exists(dst):
            p = subprocess.run(['curl', '-sS', '-L', '--fail', '--max-time', '300', '-o', dst, bun[d]['bunny_url']], capture_output=True, text=True)
            if p.returncode:
                e['status'] = 'gap: download failed ' + p.stderr.strip()[:120]
                if os.path.exists(dst): os.remove(dst)
    else:
        e['status'] = 'gap: no stored PDF (kind=%s)' % (man.get(d) or {}).get('kind', '?')
    if os.path.exists(dst):
        h = hashlib.sha256(open(dst, 'rb').read()).hexdigest()
        e['sha_ok'] = (h == want) if want else None
        e['sha256'] = h
        pi = subprocess.run(['pdfinfo', dst], capture_output=True, text=True).stdout
        for ln in pi.splitlines():
            if ln.startswith('Pages:'): e['pages'] = int(ln.split()[1])
        e['path'] = dst; e['status'] = e['status'] or 'ok'
    res.append(e)
json.dump(res, open(f'{OUT}/../fetch.json', 'w'), indent=1)
for e in res:
    print(f"{e['doc'][:58]:58} {e['counted']:3} listed={e['listed_pages'] or '-':>4} pages={e['pages'] or '-':>4} sha={e['sha_ok']} {e['status']}")
print('docs with pdf:', sum(1 for e in res if e['path']), 'pages:', sum(e['pages'] or 0 for e in res), 'gaps:', sum(1 for e in res if not e['path']))
