#!/usr/bin/env python3
"""Check every reader job: all assigned pages reported read, DONE marker present, every output line valid.
Usage: full_read_verify.py <work_dir>"""
import json, os, sys, collections
W = sys.argv[1]
jobs = json.load(open(f'{W}/jobs.json'))
tot_items = tot_pages = 0; bad = []; types = collections.Counter(); notstarted = []
for j in jobs:
    want = {(p['doc'], x) for p in j['parts'] for x in range(p['first'], p['last'] + 1)}
    pf, jf = f"{W}/out/{j['id']}.pages.txt", f"{W}/out/{j['id']}.jsonl"
    if not os.path.exists(pf):
        notstarted.append(j['id']); continue
    got, done = set(), False
    for ln in open(pf, encoding='utf-8', errors='replace'):
        ln = ln.strip()
        if ln == 'DONE': done = True; continue
        a = ln.replace(',', '\t').split()
        if len(a) >= 2 and a[-1].isdigit(): got.add((a[0], int(a[-1])))
    items = badlines = outside = 0
    if os.path.exists(jf):
        for ln in open(jf, encoding='utf-8', errors='replace'):
            ln = ln.strip()
            if not ln: continue
            try:
                it = json.loads(ln); assert it.get('quote') and it.get('type') and it.get('doc')
                items += 1; types[it['type']] += 1
                if (it['doc'], int(it['page'])) not in want: outside += 1
            except Exception: badlines += 1
    miss = sorted(want - got)
    tot_items += items; tot_pages += len(want & got)
    if miss or not done or badlines or outside:
        bad.append(dict(id=j['id'], done=done, missing_pages=len(miss), first_missing=miss[:3], bad_lines=badlines, items_outside_assignment=outside, items=items))
print(json.dumps(dict(jobs=len(jobs), not_started=notstarted, jobs_with_problems=len(bad), pages_assigned=sum(j['npages'] for j in jobs), pages_reported_read=tot_pages, items=tot_items, types=dict(types))))
for b in bad: print(json.dumps(b))
