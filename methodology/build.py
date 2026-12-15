#!/usr/bin/env python3
"""Build methodology/methodology.html from methodology.tmpl.html.

Usage, from the repository root: python3 methodology/build.py   (standard library only)
Reads data/sources.csv, data/source_provenance.csv (written by scripts/source_provenance.py) and scripts/funnel.json
(written by scripts/count_funnel.py). Stops with an error if the figures typed on the page disagree with funnel.json,
or if any counted file is missing from the provenance list.
"""
import csv, html, json, os, re
D=os.path.dirname(os.path.abspath(__file__))
F=json.load(open(os.path.join(D,'../scripts/funnel.json')))
# The figures typed into the steps below and into the template must equal the script's output.
assert (F['documents_counted'],F['files_counted'],F['workbook_rows_counted'],F['workbook_rows_all'])==(44,61,1322,1607), 'funnel.json disagrees with the page'
assert (F['recommendations_all_topics'],F['recommendations_by_type'])==(646,{'recommendation':401,'commitment':122,'target':101,'funding_estimate':22}), 'funnel.json disagrees with the page'
assert (F['recommendations_forest'],F['documents_with_forest_recommendations'],F['documents_without_forest_recommendations'])==(355,21,23), 'funnel.json disagrees with the page'
assert (F['recurring19_distinct'],F['recurring19_rows'],F['recurring19_documents'],F['recurring19_years'])==(19,228,19,[1973,2026]), 'funnel.json disagrees with the page'
assert (F['core12_rows'],F['core12_documents'])==(173,18), 'funnel.json disagrees with the page'
assert F['status_19']=={'Implemented':1,'Partly implemented':17,'No implementation reported':1}, 'funnel.json disagrees with the page'
docs=[
("1973","Natural Environmental Analysis","Study","Final","yes","yes"),
("Sep 1981","General Plan for Nashville, 1980-2000","Plan","Adopted","yes","yes"),
("1992","Concept 2010: A General Plan for Nashville-Davidson County","Plan","Adopted","yes","yes"),
("Jun 1995","Subarea 2 Plan (Parkwood-Union Hill), Planning Commission adoption minutes","Minutes","Adopted","yes","no"),
("Aug 1996","Subarea 6 Plan: 1996 Update (Bellevue), Planning Commission adoption minutes","Minutes","Adopted","yes","yes"),
("Dec 1997","Subarea 1 Plan: 1997 Update (Joelton), Planning Commission adoption minutes","Minutes","Adopted","yes","no"),
("Apr 1998","Subarea 3 Plan: 1997 Update (Bordeaux-Whites Creek), Planning Commission adoption minutes","Minutes","Adopted","yes","yes"),
("Jan 2000","Subarea 7 Plan: 1999 Update (West Nashville), Planning Commission adoption minutes","Minutes","Adopted","yes","no"),
("Feb 2003","Bellevue Community Plan: 2002 Update, Planning Commission staff report","Staff report","Adopted","yes","no"),
("Sep 2003","Bordeaux-Whites Creek Community Plan: 2003 Update, Planning Commission adoption minutes","Minutes","Adopted","yes","no"),
("Oct 2003","Joelton Community Plan: 2003 Update, Planning Commission staff report","Staff report","Adopted","yes","yes"),
("Jul 2005","Green Hills-Midtown Community Plan: 2005 Update, Planning Commission staff report","Staff report","Adopted","yes","no"),
("Apr 2006","Ordinance BL2006-1046 (conservation subdivisions in AG and AR2a)","Ordinance","Not enacted","no",""),
("Sep 2006","Parkwood-Union Hill Community Plan: 2006 Update, Planning Commission staff report","Staff report","Adopted","yes","yes"),
("Jun 2009","Green Ribbon Committee Report","Committee report","Advisory","no",""),
("Jul 2009","West Nashville Community Plan: 2009 Update, Planning Commission adoption minutes","Minutes","Adopted","yes","yes"),
("Nov 2009","Green Infrastructure Master Plan","Plan","Final","yes","yes"),
("2010","Tree Canopy Assessment","Study","Final","yes","yes"),
("Mar 2011","Nashville Open Space Plan (Nashville: Naturally)","Plan","Final","yes","yes"),
("Jan 2012","Bellevue Community Plan: 2011 Update, Planning Commission adoption minutes","Minutes","Adopted","yes","yes"),
("Jan 2013","Unified Flood Preparedness Plan","Plan","Final","yes","no"),
("2013","NashvilleNext Background Report: Natural Resources and Green Spaces","Background report","Background","no",""),
("Jan 2014","Home Buyout Program Internal Audit (Metro Water Services)","Report","Final","yes","yes"),
("Jun 2015","NashvilleNext: A General Plan (Volumes I to IV, 17 files)","Plan","Adopted; amended Aug 2017","yes","yes"),
("Jun 2015","Planning Commission minutes, June 22, 2015","Minutes","Final","yes","no"),
("Apr 2016","Planning Commission minutes, April 28, 2016","Minutes","Final","yes","no"),
("May 2016","Planning Commission minutes, May 26, 2016","Minutes","Final","yes","no"),
("2016","Urban Forestry and Landscape Master Plan","Plan","Final; not adopted","yes","yes"),
("Mar 2017","Plan to Play: Parks and Greenways Master Plan","Plan","Final","yes","yes"),
("Jun 2017","Ordinance BL2017-725 (Conservation Assistance Grant Fund)","Ordinance","Enacted","yes","no"),
("2017","Livable Nashville","Plan","Draft","no",""),
("Dec 2019","MS4 Annual Report FY19 (Metro Water Services)","Report","Final","yes","yes"),
("2021","Sustainability Advisory Committee Climate Mitigation Action Plan","Committee report","Advisory","no",""),
("Aug 2021","Ordinance BL2021-829 (tree protection on Metro properties)","Ordinance","Enacted","yes","no"),
("Apr 2022","Planning Commission minutes, April 28, 2022","Minutes","Final","yes","no"),
("Dec 2023","Urban Tree Canopy Assessment","Study","Final","yes","yes"),
("Apr 2024","Executive Order 41 (Amended): Tree Policy","Executive order","Issued","yes","no"),
("Sep 2024","Climate Adaptation and Resilience Plan","Plan","Final","yes","yes"),
("Jun 2025","Stormwater Master Plan","Plan","Draft","no",""),
("Oct 2025","Resolution RS2025-1549 (recognizing the Highland Rim Forest)","Resolution","Adopted","yes","no"),
("Oct 2025","Resolution RS2025-1556 (Beaman Park grant application)","Resolution","Adopted","yes","no"),
("Mar 2026","Davidson County Ecological Conservation Strategy (project page)","Web page","In progress","yes","no"),
("Apr 2026","Multi-Hazard Mitigation Plan","Plan","Adopted; FEMA approved","yes","yes"),
("Jun 2026","Plan to Play 2026 Update (with Appendix, 2 files)","Plan","Approved by Park Board","yes","yes"),
("Jul 2026","Mayor's release: Beaman Park acquisition","Media release","Issued","yes","no"),
("Sep 2026","Parks Board meeting agenda, September 1, 2026","Agenda","Final","yes","no"),
("2022","Metro Code 17.28.030, Hillside development standards","Code","In force; last amended 2022","yes","no"),
("2025","Metro Code 17.28.065, Trees","Code","In force; last amended 2025","yes","no"),
("2022","Metro Code 17.40.440, Tree protection and replacement","Code","In force; last amended 2022","yes","no"),
("Jun 2024","Subdivision Regulations Chapter 4 (Rural Character Subdivisions)","Regulation","Adopted; amended June 2024","yes","no"),
]
assert len(docs)==50 and sum(d[4]=="yes" for d in docs)==44 and sum(d[5]=="yes" for d in docs)==21
# Counts come from data/sources.csv, never typed by hand.
src=[r for r in csv.DictReader(open(os.path.join(D,'../data/sources.csv'))) if r['counted'] in ('yes','no')]
group=lambda r: 'NashvilleNext' if r['counted']=='yes' and r['doc'].startswith('NashvilleNext') else ('Plan_to_Play_2026' if r['doc'].startswith('Plan_to_Play_2026') else r['doc'])
COUNTED=len({group(r) for r in src if r['counted']=='yes'}); NC=[r for r in src if r['counted']=='no']; NOTCOUNTED=len({group(r) for r in NC})
assert COUNTED==sum(d[4]=='yes' for d in docs), (COUNTED, 'sources.csv disagrees with the document list above')
def why(r):
    t=r['not_counted_reason']
    if t.startswith('Pending extraction'): return 'Not yet read into the data'
    if t.startswith('Delivery evidence'): return 'Budget record, used only as evidence of what Metro funded'
    if t.startswith('Uncounted source'): return 'Background source only'
    return t
NCROWS="\n".join(f'<tr class="unc"><td>{html.escape(r["title"])}</td><td>{html.escape(why(r))}</td></tr>' for r in NC)
docs=[d for d in docs if d[4]=='yes']
rows="\n".join(f'<tr class="{"" if d[4]=="yes" else "unc"}"><td>{html.escape(d[0])}</td><td>{html.escape(d[1])}</td><td>{d[2]}</td><td>{html.escape(d[3])}</td><td class="c">{"Yes" if d[5]=="yes" else ("" if d[4]=="no" else "No")}</td></tr>' for d in docs)
steps=[("44","documents","We gathered Metro's documents","Adopted plans, studies and reports from 1973 to 2026, plus the laws, code and minutes that show what Metro actually did."),
("1,322","statements","We copied out the statements","Statements about forests, trees, open space and steep slopes, word for word, with its page number."),
("355","forest recommendations","We kept the ones that ask Metro to act","Recommendations, commitments, targets and cost estimates for the forest, found in 21 documents."),
("19","recommendations, made 228 times","We grouped the ones that ask for the same thing","The same request in different words counts once as a recommendation and each time as a mention."),
("7","enacted rules","We looked for what was actually done","Ordinances, code, executive orders, budgets and minutes: proof of action, not more plans."),
("1 of 19","fully implemented","We scored each recommendation","1 fully implemented, 17 carried out in part, 1 with no implementation reported.")]
W=640;H=74*6+10;svg=[f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Six steps from 44 documents to 1 of 19 recommendations fully implemented">']
for i,(n,u,t,d) in enumerate(steps):
    y=8+i*74; w=W-i*52; x=(W-w)/2; fill="#1f4d36" if i<5 else "#b3261e"
    op=1-i*0.1 if i<5 else 1
    svg.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="62" rx="6" fill="{fill}" fill-opacity="{op:.2f}"/>')
    svg.append(f'<text x="{x+16:.0f}" y="{y+40}" font-size="27" font-weight="700" fill="#fff" font-family="Helvetica Neue,Helvetica,Arial,sans-serif">{html.escape(n)}</text>')
    tx=x+16+ (len(n)*16+18)
    svg.append(f'<text x="{tx:.0f}" y="{y+25}" font-size="13" font-weight="700" fill="#fff" font-family="Helvetica Neue,Helvetica,Arial,sans-serif">{i+1}. {html.escape(t)}</text>')
    svg.append(f'<text x="{tx:.0f}" y="{y+45}" font-size="11" fill="#e7efe9" font-family="Helvetica Neue,Helvetica,Arial,sans-serif">{html.escape(u)}</text>')
svg.append('</svg>')
desc="".join(f'<li><b>{i+1}. {html.escape(t)}.</b> {html.escape(d)}</li>' for i,(n,u,t,d) in enumerate(steps))
# Where each counted file came from, and its fingerprint (data/source_provenance.csv).
PROV=[r for r in csv.DictReader(open(os.path.join(D,'../data/source_provenance.csv'),encoding='utf-8')) if r['counted']=='yes']
assert {r['doc'] for r in PROV}=={r['doc'] for r in src if r['counted']=='yes'}, 'source_provenance.csv is out of date; run scripts/source_provenance.py'
def yr(r):
    m=re.search(r'(19|20)\d\d',r['date']); return int(m.group(0)) if m else 9999
def fp(r):
    if r['sha256']: return f'<code>{r["sha256"][:16]}</code>'+('' if r['sha256_of']=='the PDF as retrieved' else '<br>of a saved text copy')
    return 'None: web page' if 'Web page' in r['notes'] else 'None recorded'
def copy(r):
    if r['local_copy']!='none': return 'In this repository; fingerprint checked'
    if r['archive_copy_url']: return 'Archive copy, same fingerprint'
    return 'Official URL only'
PROV.sort(key=lambda r:(yr(r),r['document'],r['doc']))
SOURCES="\n".join(f'<tr><td>{html.escape(r["title"])}<br><span class="id">{html.escape(r["doc"])}</span></td><td>{html.escape(r["date"])}</td><td>{html.escape(r["obtained_from"])}</td><td>{fp(r)}</td><td>{copy(r)}</td></tr>' for r in PROV)
NFILES=len(PROV); NSHA=sum(1 for r in PROV if r['sha256']); NLOCAL=sum(1 for r in PROV if r['local_copy']!='none')
tpl=open(os.path.join(D,'methodology.tmpl.html')).read()
open(os.path.join(D,'methodology.html'),'w').write(tpl.replace('{{FUNNEL}}',"\n".join(svg)).replace('{{STEPS}}',desc).replace('{{ROWS}}',rows).replace('{{NCROWS}}',NCROWS).replace('{{COUNTED}}',str(COUNTED)).replace('{{NOTCOUNTED}}',str(NOTCOUNTED)).replace('{{SOURCES}}',SOURCES).replace('{{NFILES}}',str(NFILES)).replace('{{NSHA}}',str(NSHA)).replace('{{NLOCAL}}',str(NLOCAL)))
print('ok')
