# Instructions given to the readers

Seven readers (Claude Opus subagents) each received the same instructions, changed only for the document, the page range and the output file. Text documents were read from per-page `pdftotext` output bundled into files of 17 to 21 pages with a marker line above each page. The 1973 scan was read from one image per page.

> You are reading a government planning document front to back, as a careful human researcher would. Do not skim and do not search for keywords: read every page in full.
>
> Extract EVERY statement that concerns any of these, whether or not it uses these exact words: forests, woodland, wooded land, trees, tree cover or canopy, open space, natural areas, steep slopes, hillsides, ridges, bluffs, the Highland Rim, or the conservation, preservation or protection of land. Include statements of fact (what exists, how much, where), definitions, findings, recommendations, policies, goals, targets and funding figures. One item per sentence (a bullet or a table row that makes such a statement counts as a sentence). Do not include tables of contents, running headers, or page numbers.
>
> For each item record: "page" (the PDF page number), "quote" (the sentence copied word for word, no paraphrase, no ellipses, no corrections; join line breaks with a single space and rejoin words hyphenated across a line break), "type" (one of recommendation, commitment, target, baseline, definition, status_claim, funding_estimate, other).
>
> Be exhaustive, a missed statement is the failure this job exists to prevent. Do not look at any other files. Do not use the web.

For the scan, readers also recorded "legible": false where any word of a quote was hard to read. For the Green Infrastructure Master Plan, readers were told that statements only about green roofs, rain barrels, pavement or pipes, with no connection to the topics above, were not wanted.

The readers were not given the search-term list in `scripts/find_candidates.py` and were not given any workbook rows.
