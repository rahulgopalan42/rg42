Helper scripts used to run batch 3 (28-29 Nov 2026). They were written in the session scratchpad and are kept here so a later
session can run them. Run them with the scratchpad venv python and -I. Two things to adjust if the scratchpad path has changed:
newpairs.py calls within.py from its own folder; snap.py writes snap.last and reads snap.stop in its own folder.

snap.py      commits and pushes the research files every three minutes while researchers write (stop: touch snap.stop next to it)
nx.sh        nx.sh "<note>": logs the note against the key at the top of batches/b03/pending.txt, removes that key, prints it
auditq.py    auditq.py <first number> <rows per file>: queue files in_hNN.jsonl for the names the audits found on no list
within.py    name-overlap pairs inside the whole new list (all batches plus the older sheet) -> scratch_dedupe/within.txt
newpairs.py  pairs added since the last duplicate review -> scratch_dedupe/pairs_new.txt and within_NN
vcons.py     vcons.py <xlsx>: checks the consolidated workbook (headers, ranking, repeats, master and F1 matches)
where.py     where.py "Name" ...: where a name sits on the built list (ranked, verification, excluded and why)
f1parents.py rows whose parent or shareholder is a current F1 partner
dist2.py     score bands against whether a company's news was read
to_xls.py    python3 to_xls.py <xlsx> <xls> (system python3 with LibreOffice): the workbook as one .xls file, which a download cannot unpack into a folder
cmp_xls.py   cmp_xls.py <xlsx> <xls> (venv python, pip install xlrd==2.0.1): tab names, every cell value, fills, frozen header and filters of the .xls against the .xlsx
list_page.py list_page.py <xlsx> <dir> (venv python): index.html and brands.json for the "F1 New Brands" page in the Claude app; the page itself is list_page.html
remove_rows.py remove_rows.py <in.xlsx> <out.xlsx> <names.json> (venv python): takes rows off a delivered workbook and changes nothing else (values, formatting, order)
tier_sort.py   tier_sort.py <in.xlsx> <out.xlsx> (venv python): sorts every tab Tier 1 to Tier 5 (score inside a tier) and puts a Summary tab first (brands per tab, split by tier)
