#!/usr/bin/env python3
"""Merge two independent classification passes over the full-read-only action statements.
Usage: full_read_classify_merge.py <work_dir> <repo_dir> <review_dir>"""
import csv, json, glob, sys, collections, re
W, REPO, REV = sys.argv[1:4]
asks = {}
for l in open(f'{REV}/full_read_only_asks.jsonl', encoding='utf-8'):
    a = json.loads(l); asks[a['id']] = a
def load(tag):
    d, dup, bad = {}, 0, 0
    for f in sorted(glob.glob(f'{W}/classify/out/{tag}[0-9][0-9].jsonl')):
        for l in open(f, encoding='utf-8', errors='replace'):
            l = l.strip()
            if not l: continue
            try:
                o = json.loads(l); i = o['id']; m = str(o.get('match', 'none')).strip()
                o['match'] = m if re.fullmatch(r'P(0[1-9]|1[0-9])', m) else 'none'
                if i in d: dup += 1
                d[i] = o
            except Exception: bad += 1
    return d, dup, bad
A, da, ba = load('A'); B, db, bb = load('B')
src = {r['doc']: r['counted'] for r in csv.DictReader(open(f'{REPO}/data/sources.csv', encoding='utf-8'))}
f = json.load(open(f'{REPO}/scripts/funnel.json'))
def docname(d):
    if d.startswith('NashvilleNext_Vol'): return 'NashvilleNext'
    if d.startswith('Plan_to_Play_2026'): return 'Plan_to_Play_2026'
    return d
EN = ('Metro_Code', 'Ordinance', 'Resolution', 'Executive', 'Subdivision')
out = []; S = collections.Counter(); perP = collections.Counter(); perDoc = collections.Counter(); loose = collections.Counter()
for i, a in asks.items():
    x, y = A.get(i), B.get(i)
    if not x or not y: S['missing_in_a_pass'] += 1; continue
    counted = src.get(a['doc']) == 'yes'; enacted = a['doc'].startswith(EN)
    both = x['match'] == y['match']
    S['agree'] += both
    S['agree_none'] += both and x['match'] == 'none'
    S['agree_match'] += both and x['match'] != 'none'
    S['one_says_match'] += (x['match'] != 'none') != (y['match'] != 'none')
    S['both_match_different_rec'] += x['match'] != 'none' and y['match'] != 'none' and not both
    cls = 'none'
    if both and x['match'] != 'none':
        strong = x.get('confidence') in ('high', 'medium') and y.get('confidence') in ('high', 'medium')
        docvoice = x.get('voice') == 'document' and y.get('voice') == 'document'
        if not counted: cls = 'agreed match, document not counted'
        elif enacted: cls = 'agreed match, enacted rule (not counted by rule)'
        elif not docvoice: cls = 'agreed match, not clearly the document speaking'
        elif strong: cls = 'agreed match, counted document, document speaking, both high or medium'
        else: cls = 'agreed match, counted document, document speaking, a low confidence'
        S[cls] += 1
        if cls.endswith('both high or medium'): perP[x['match']] += 1; perDoc[docname(a['doc'])] += 1
        if cls.startswith('agreed match, counted document'): loose[x['match']] += 1
    elif x['match'] != y['match']: cls = 'passes disagree'
    out.append(dict(id=i, doc=a['doc'], page=a['page'], type=a['type'], quote=a['quote'], check=a['check'], pass_a=x['match'], conf_a=x.get('confidence'), voice_a=x.get('voice'), why_a=x.get('why'),
                    pass_b=y['match'], conf_b=y.get('confidence'), voice_b=y.get('voice'), why_b=y.get('why'), result=cls))
with open(f'{REV}/full_read_only_asks_classified_twice.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
n = len(out); po = S['agree'] / n
ca, cb = collections.Counter(o['pass_a'] for o in out), collections.Counter(o['pass_b'] for o in out)
pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n / n
res = dict(asks=len(asks), pass_a_lines=len(A), pass_b_lines=len(B), duplicates=[da, db], bad_lines=[ba, bb], compared=n, agreement=round(po, 4), kappa=round((po - pe) / (1 - pe), 4),
           pass_a_matches=n - ca['none'], pass_b_matches=n - cb['none'], tallies=dict(S), strong_by_recommendation=dict(sorted(perP.items())), strong_or_low_by_recommendation=dict(sorted(loose.items())),
           strong_by_document=dict(perDoc.most_common()), strong_documents_not_among_the_13=sorted(set(perDoc) - set(f['recurring19_document_list'])))
json.dump(res, open(f'{REV}/classification_summary.json', 'w'), indent=1); print(json.dumps(res, indent=1))
