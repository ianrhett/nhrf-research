#!/usr/bin/env python3
"""Write data/source_provenance.csv: for every document on the Sources tab, where it came from and how to check
that a copy is the file the coding used.

Usage: python3 scripts/source_provenance.py [--check]
Reads data/sources.csv (the CSV twin of the workbook's Sources tab, left unchanged so the build scripts and the
add scripts that rewrite it keep working), sources/MANIFEST.csv (fingerprint, size, pages, retrieval date) and
sources/BUNNY-URLS.csv (archived copy of each file). For every PDF kept in sources/ it computes the SHA-256 again
and compares it with the manifest. Python standard library only.

Columns: doc (the file ID used on every row of recommendation_statements.csv), document (the counted document it
belongs to: the 17 NashvilleNext files are one document, and so are the two Plan to Play 2026 files), counted,
title, date (adopted or published, as on the Sources tab), obtained_from (who published the copy we read),
source_url (the official address), retrieved, archive_copy_url, sha256 (of the file read), sha256_of (what the
fingerprint is of), bytes, pages, local_copy (path in this repository, or none), local_check (match, MISMATCH or
no local copy), notes.

With --check it writes nothing and exits 1 if the CSV on disk differs from what it would write, if any counted
file has neither a fingerprint nor a note, or if any local copy fails its fingerprint.
"""
import csv, glob, hashlib, io, os, sys
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'source_provenance.csv')
HEAD = ['doc', 'document', 'counted', 'title', 'date', 'obtained_from', 'source_url', 'retrieved', 'archive_copy_url',
        'sha256', 'sha256_of', 'bytes', 'pages', 'local_copy', 'local_check', 'notes']
HOSTS = {
    'www.nashville.gov': 'Metro Nashville website (nashville.gov)',
    'nashville.gov': 'Metro Nashville website (nashville.gov)',
    'filetransfer.nashville.gov': 'Metro Nashville file portal (filetransfer.nashville.gov)',
    'legisarchive.nashville.gov': 'Metro Council legislative archive (legisarchive.nashville.gov)',
    'webapi.legistar.com': 'Metro Council legislative records (Legistar web API)',
    'library.municode.com': 'Metro Code of Laws on Municode',
    'engage.nashville.gov': 'Metro engagement site (engage.nashville.gov)',
    'www.nashvillehighlandrimforest.org': "Alliance website, archive copy of a Metro scan (nashvillehighlandrimforest.org)",
}


def document_of(doc):
    if doc.startswith('NashvilleNext_'):
        return 'NashvilleNext'
    if doc.startswith('Plan_to_Play_2026'):
        return 'Plan_to_Play_2026'
    return doc


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def rows():
    src = [r for r in csv.DictReader(open(os.path.join(ROOT, 'data', 'sources.csv'), encoding='utf-8'))
           if r['counted'] in ('yes', 'no')]
    man = {r['doc']: r for r in csv.DictReader(open(os.path.join(ROOT, 'sources', 'MANIFEST.csv'), encoding='utf-8'))}
    bunny = {r['doc']: r for r in csv.DictReader(open(os.path.join(ROOT, 'sources', 'BUNNY-URLS.csv'), encoding='utf-8')) if r['doc']}
    # A kept PDF is matched to its row by file name (<doc>_sha256-<prefix>.pdf) or, for older copies kept under
    # another name, by its fingerprint.
    local, by_sha = {}, {}
    for p in sorted(glob.glob(os.path.join(ROOT, 'sources', '*.pdf'))):
        local[os.path.basename(p).split('_sha256-')[0]] = p
        by_sha[sha256(p)] = p
    out, problems = [], []
    for s in src:
        d = s['doc']
        # Second-corpus file IDs carry the adoption date after the manifest ID.
        m = man.get(d) or next((man[k] for k in sorted(man, key=len, reverse=True) if d.startswith(k + '_')), None)
        b = bunny.get(d) or (bunny.get(m['doc']) if m else None)
        host = urlparse(s['source_url']).netloc
        sha = m['sha256'] if m else ''
        kind = m['kind'] if m else ''
        notes = []
        if sha and kind == 'pdf':
            sha_of = 'the PDF as retrieved'
        elif sha:
            sha_of = 'a saved text copy of the official page (the copy is not in this repository)'
        else:
            sha_of = ''
        path = local.get(d) or by_sha.get(sha)
        if path:
            got = sha256(path)
            lpath = os.path.relpath(path, ROOT)
            check = 'match' if got == sha else 'MISMATCH'
            if check != 'match':
                problems.append(f'{d}: local copy {got} differs from manifest {sha}')
        else:
            lpath, check = 'none', 'no local copy'
        if not m:
            notes.append('Not in sources/MANIFEST.csv: no fingerprint was recorded for the file read. Check against the official URL.')
        elif not sha:
            notes.append('Web page with no fixed file, so no fingerprint. ' + m['notes'])
        elif kind != 'pdf':
            notes.append(m['notes'])
        if m and m['status'] and ('scan' in m['status'].lower() or 'OCR' in m['status']):
            notes.append('Status on the manifest: ' + m['status'] + '.')
        if lpath == 'none' and b:
            notes.append('No copy in this repository; the archive copy has the same fingerprint as the file read.')
        elif lpath == 'none' and sha:
            notes.append('No copy in this repository and no archive copy; fetch the official URL and compare its SHA-256.')
        if s['counted'] == 'yes' and not sha and not notes:
            problems.append(f'{d}: counted, no fingerprint and no note')
        out.append({
            'doc': d, 'document': document_of(d), 'counted': s['counted'], 'title': s['title'], 'date': s['date'],
            'obtained_from': HOSTS.get(host, host), 'source_url': s['source_url'],
            'retrieved': m['retrieved'] if m else '', 'archive_copy_url': b['bunny_url'] if b else '',
            'sha256': sha, 'sha256_of': sha_of, 'bytes': m['bytes'] if m else '', 'pages': (m['pages'] if m else '') or s['pdf_pages'],
            'local_copy': lpath, 'local_check': check, 'notes': ' '.join(notes)})
    return out, problems


def render(out):
    buf = io.StringIO()
    w = csv.DictWriter(buf, HEAD, lineterminator='\n')
    w.writeheader()
    w.writerows(out)
    return buf.getvalue()


if __name__ == '__main__':
    out, problems = rows()
    text = render(out)
    counted = [r for r in out if r['counted'] == 'yes']
    print(f"{len(out)} files listed; {len(counted)} counted files in {len({r['document'] for r in counted})} documents; "
          f"{sum(1 for r in counted if r['sha256'])} counted files fingerprinted; "
          f"{sum(1 for r in counted if r['local_copy'] != 'none')} counted files kept in this repository, all checked: "
          f"{all(r['local_check'] == 'match' for r in out if r['local_copy'] != 'none')}")
    if '--check' in sys.argv[1:]:
        if not os.path.exists(OUT) or open(OUT, encoding='utf-8').read() != text:
            problems.append(f'{os.path.relpath(OUT, ROOT)} is out of date; run without --check')
        for p in problems:
            print('PROBLEM', p)
        sys.exit(1 if problems else 0)
    for p in problems:
        print('PROBLEM', p)
    open(OUT, 'w', encoding='utf-8', newline='').write(text)
    print('wrote', os.path.relpath(OUT, ROOT))
    sys.exit(1 if problems else 0)
