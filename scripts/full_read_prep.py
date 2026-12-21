#!/usr/bin/env python3
import json, os, subprocess, sys, statistics
from concurrent.futures import ThreadPoolExecutor
W = sys.argv[1]
docs = [e for e in json.load(open(f'{W}/fetch.json')) if e['path']]
def one(e):
    d = e['doc']; pd = f'{W}/pages/{d}'; os.makedirs(pd, exist_ok=True)
    n = e['pages']; chars = []
    for p in range(1, n + 1):
        f = f'{pd}/p{p}.txt'
        if True:
            subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), e['path'], f], capture_output=True)
        try: chars.append(len(' '.join(open(f, errors='replace').read().split())))
        except Exception: chars.append(0)
    e['chars'] = chars
    e['median_chars'] = statistics.median(chars) if chars else 0
    e['low_text_pages'] = [i + 1 for i, c in enumerate(chars) if c < 200]
    return e
with ThreadPoolExecutor(8) as ex: docs = list(ex.map(one, docs))
json.dump(docs, open(f'{W}/prep.json', 'w'))
for e in docs:
    print(f"{e['doc'][:58]:58} pages={e['pages']:>4} median_chars={int(e['median_chars']):>5} low_text={len(e['low_text_pages']):>4}")
print('total low-text pages', sum(len(e['low_text_pages']) for e in docs))
