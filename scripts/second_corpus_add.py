"""Add the second corpus (pre-2015 Rim community plan records, WP-010) to the workbook: 12 Sources rows,
the Commitments rows both models put in scope, and promise_groups rows for the rows both models gave the same
recommendation (P01-P19). Coding and both models' readings: reviews/2026-12-14-community-plans-pre2015/SECOND-CORPUS/CODING.csv.

Usage: python3 second_corpus_add.py <repo_root> [--write]
Needs openpyxl and poppler's pdftotext and pdfinfo. Rechecks every excerpt against the text of its stated PDF page
and exits without writing on any miss. A dry run on a workbook that already holds the 12 records prints the check
and exits 0; --write then refuses, so the fold-in cannot be applied twice.
After --write, run promise_counts.py, recommendations_tab.py, count_funnel.py and cover_sheet.py.
"""
import csv, re, subprocess, sys
from copy import copy
import openpyxl

ROOT = sys.argv[1]
CDIR = f'{ROOT}/data'
XLSX = f'{CDIR}/NHRF_Recommendations.xlsx'
REV = f'{ROOT}/reviews/2026-12-14-community-plans-pre2015'

RECORDS = {
    'Joelton_Subarea1_1997Update_1997-12-11': ('Subarea 1 Plan: 1997 Update (Joelton), Planning Commission meeting minutes', 'December 11, 1997', 'Planning Commission minutes (adoption record)', 'https://www.nashville.gov/sites/default/files/2021-10/Planning-Minutes-1997-12-11.pdf'),
    'Joelton_Subarea1_2003Update_2003-10-09': ('Joelton Community Plan: 2003 Update, Planning Commission staff report', 'October 9, 2003', 'Planning Commission staff report (adoption record)', 'https://www.nashville.gov/sites/default/files/2021-10/Planning-October-9-2003-Staff-reports.pdf'),
    'Parkwood_UnionHill_Subarea2_1995Plan_1995-06-29': ('Subarea 2 Plan (Parkwood-Union Hill), Planning Commission meeting minutes', 'June 29, 1995', 'Planning Commission minutes (adoption record)', 'https://www.nashville.gov/sites/default/files/2021-10/Planning-Minutes-1995-06-29.pdf'),
    'Parkwood_UnionHill_Subarea2_2006Update_2006-09-28': ('Parkwood-Union Hill Community Plan: 2006 Update, Planning Commission staff report', 'September 28, 2006', 'Planning Commission staff report (adoption record)', 'https://www.nashville.gov/sites/default/files/2021-09/060928sr.pdf'),
    'Bordeaux_WhitesCreek_Subarea3_1997Update_1998-04-16': ('Subarea 3 Plan: 1997 Update (Bordeaux-Whites Creek), Planning Commission meeting minutes', 'April 16, 1998', 'Planning Commission minutes (adoption record)', 'https://www.nashville.gov/sites/default/files/2021-10/Planning-Minutes-1998-04-16.pdf'),
    'Bordeaux_WhitesCreek_Subarea3_2003Update_2003-09-25': ('Bordeaux-Whites Creek Community Plan: 2003 Update, Planning Commission meeting minutes', 'September 25, 2003', 'Planning Commission minutes (procedural adoption record only)', 'https://www.nashville.gov/sites/default/files/2021-10/Planning-September-25-2003-Minutes.pdf'),
    'Bellevue_Subarea6_1996Update_1996-08-08': ('Subarea 6 Plan: 1996 Update (Bellevue), Planning Commission meeting minutes', 'August 8, 1996', 'Planning Commission minutes (adoption record)', 'https://www.nashville.gov/sites/default/files/2021-10/Planning-Minutes-1996-08-08.pdf'),
    'Bellevue_Subarea6_2002Update_2003-02-13': ('Bellevue Community Plan: 2002 Update, Planning Commission staff report', 'February 13, 2003', 'Planning Commission staff report (adoption record)', 'https://www.nashville.gov/sites/default/files/2021-10/Planning-February-13-2003-Staff-reports.pdf'),
    'Bellevue_Subarea6_2011Update_2012-01-26': ('Bellevue Community Plan: 2011 Update, Planning Commission meeting minutes', 'January 26, 2012', 'Planning Commission minutes (adoption record)', 'https://www.nashville.gov/sites/default/files/2021-09/January-26-2012-Minutes.pdf'),
    'WestNashville_Subarea7_1999Update_2000-01-20': ('Subarea 7 Plan: 1999 Update (West Nashville), Planning Commission meeting minutes', 'January 20, 2000', 'Planning Commission minutes (procedural adoption record only)', 'https://www.nashville.gov/sites/default/files/2021-10/Planning-Minutes-2000-01-20.pdf'),
    'WestNashville_Subarea7_2009Update_2009-07-23': ('West Nashville Community Plan: 2009 Update, Planning Commission meeting minutes', 'July 23, 2009', 'Planning Commission minutes (adoption record)', 'https://www.nashville.gov/sites/default/files/2021-09/090723m.pdf'),
    'GreenHillsMidtown_Subarea10_2005Update_2005-07-28': ('Green Hills-Midtown Community Plan: 2005 Update, Planning Commission staff report', 'July 28, 2005', 'Planning Commission staff report (adoption record)', 'https://www.nashville.gov/sites/default/files/2021-09/050728sr.pdf'),
}
NOTE = 'Second corpus (pre-2015 Rim community plan record, WP-010; read 2026-12-14). Coded by Claude and ChatGPT; counted only where both agree. See reviews/2026-12-14-community-plans-pre2015/SECOND-CORPUS/CODING.csv.'

n = lambda s: re.sub(r'\s+', ' ', s.replace('\xa0', ' ').translate(str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"', '–': '-', '—': '-'}))).strip()
core = lambda s: re.sub(r'[^a-z0-9]+', '', n(s).lower())
pdf_of = {}
import glob, os
for p in glob.glob(f'{ROOT}/sources/*_sha256-*.pdf'):
    pdf_of[os.path.basename(p).split('_sha256-')[0]] = p

def page_text(doc, first, last):
    run = lambda *o: subprocess.run(['pdftotext', *o, '-f', str(first), '-l', str(last), pdf_of[doc], '-'], capture_output=True, text=True).stdout
    hdr = lambda t: re.sub(r'Metro Planning Commission Meeting of \d+/\d+/\d+', ' ', t)
    return core(hdr(run('-layout'))) + '|' + core(hdr(run()))

def metric(text):
    t = n(text)
    if len(t) <= 90:
        return t
    return t[:90].rsplit(' ', 1)[0] + ' ...'

coding = list(csv.DictReader(open(f'{REV}/SECOND-CORPUS/CODING.csv', encoding='utf-8')))
for r in coding:
    r['excerpt'] = re.sub(r'\s*Metro Planning Commission Meeting of \d+/\d+/\d+\s*', ' ', r['excerpt'])
rows, bad = [], []
for r in coding:
    doc = r['file'].split('_sha256-')[0]
    pg = int(r['pdf_page'].split('-')[0])
    txt = page_text(doc, pg, int(r['pdf_page'].split('-')[-1]) + 1)
    if any(core(part)[:160] not in txt for part in r['excerpt'].split('...') if core(part)):
        bad.append((r['id'], doc, pg))
    notes = NOTE + f" Row {r['id']}."
    if r['item_type'] == 'split_reading':
        notes += f" The models read the type differently (Claude {r['claude_type']}, ChatGPT {r['chatgpt_type']}), so it is not counted as a recommendation."
    if r['claude_category'] != r['chatgpt_category']:
        notes += f" Category readings: Claude {r['claude_category']}, ChatGPT {r['chatgpt_category']}."
    if r['adjudication']:
        notes += ' ' + r['adjudication']
    rows.append([doc, pg, r['category'], r['item_type'], metric(r['excerpt']), None, None, None, 'Metro Planning Commission',
                 n(r['excerpt']), notes, 'verified', RECORDS[doc][3], None, None, r['promise_id'] or None])

wb = openpyxl.load_workbook(XLSX)
have = {r[0] for r in wb['Sources'].iter_rows(min_row=2, values_only=True)}
bad += [('source exists', d) for d in RECORDS if d in have]
bad += [('no pdf', d) for d in RECORDS if d not in pdf_of]
print('rows', len(rows), 'P rows', sum(1 for r in rows if r[15]), 'bad', bad)
if bad and all(b[0] == 'source exists' for b in bad) and '--write' not in sys.argv:
    # Dry run on a workbook that already holds the 12 records: the excerpt check above still ran on every row.
    print('already in the workbook; every excerpt matches the text of its stated page')
    sys.exit(0)
if bad or '--write' not in sys.argv:
    sys.exit(1 if bad else 0)

def append(ws, new, width):
    last = max(r for r in range(1, ws.max_row + 1) if ws.cell(r, 1).value is not None)
    for k, r in enumerate(new, 1):
        for col in range(1, width + 1):
            s, d = ws.cell(last, col), ws.cell(last + k, col)
            d.value = r[col - 1]
            d.font, d.alignment, d.border, d.fill, d.number_format = copy(s.font), copy(s.alignment), copy(s.border), copy(s.fill), s.number_format
    return last

cm = wb['Commitments']
first = append(cm, rows, 16) + 1

ws = wb['Sources']
total_r = next(r for r in range(1, ws.max_row + 1) if ws.cell(r, 1).value == 'Total')
tail = [[(c.value, c._style) for c in ws[r]] for r in range(total_r, ws.max_row + 1)]
style = [c._style for c in ws[total_r - 1]]
srcs = []
for d, (title, date, status, url) in RECORDS.items():
    pages = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf_of[d]], capture_output=True, text=True).stdout).group(1))
    reason = None
    srcs.append([d, title, date, status, pages, url, None, 'yes', reason,
                 f'Repo copy: sources/{os.path.basename(pdf_of[d])} (SHA-256 in the file name and in reviews/2026-12-14-community-plans-pre2015/RETRIEVAL.md).'])
for i, s in enumerate(srcs):
    s[6] = f'=COUNTIF(Commitments!$A:$A,A{total_r + i})'
    for col, v in enumerate(s, 1):
        ws.cell(total_r + i, col).value = v
        ws.cell(total_r + i, col)._style = copy(style[col - 1])
for i, cells in enumerate(tail):
    for col, (v, st) in enumerate(cells, 1):
        c = ws.cell(total_r + len(srcs) + i, col)
        c.value, c._style = v, copy(st)
ws.cell(total_r + len(srcs), 7).value = f'=SUM(G2:G{total_r + len(srcs) - 1})'
wb.save(XLSX)

with open(f'{CDIR}/promise_groups.csv', 'a', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    for k, r in enumerate(rows):
        if r[15]:
            w.writerow([first + k, r[0], r[1], r[4], r[15]])

def dump(name, path, skip_blank):
    out = [['' if v is None else v for v in r] for r in wb[name].iter_rows(values_only=True)]
    if skip_blank:
        out = [r for r in out if any(x != '' for x in r)]
    with open(path, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n' if path.endswith('recommendation_statements.csv') else '\r\n').writerows(out)
dump('Commitments', f'{CDIR}/recommendation_statements.csv', False)
dump('Sources', f'{CDIR}/sources.csv', True)
print('written; first new Commitments row', first)
