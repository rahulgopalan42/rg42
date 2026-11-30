"""snip.py [file glob ...]      (python3; run from anywhere)
Lists figures that still count although the record says they were seen only in a search-result summary (not on an opened page).
Default: every h queue file. Fix by hand: set the figure's kind to "estimated" and its source to "search snippet of <url>", which
score.unverified_figure then leaves out. Run after each wave of queue results (see CHECKPOINT.md)."""
import glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import score as S
BD = os.path.join(H, 'batches', 'b03')
PAT = re.compile(r'(?i)search[- ](result|summar|snippet|tool)|websearch|snippet')
NOTE = re.compile(r'(?i)(figure|revenue|price|funding|valuation|aum|turnover|sales)[^.;]{0,90}(search[- ](result|summar|snippet)|snippet)|(search[- ](result|summar|snippet)|snippet)[^.;]{0,90}(figure|revenue|price|funding|valuation|aum|turnover|sales)')
files = []
for g in (sys.argv[1:] or ['h*_queue.jsonl']): files += glob.glob(os.path.join(BD, g))
n = 0
for fp in sorted(files):
    for l in open(fp, encoding='utf-8'):
        l = l.strip()
        if not l.startswith('{'): continue
        try: d = json.loads(l)
        except Exception: continue
        cnt = [f for f in d.get('fin') or [] if isinstance(f, dict) and not S.unverified_figure(f)]
        if not cnt: continue
        ex = str(d.get('exception_note') or '') + ' ' + str(d.get('notes') or '') + ' ' + str(d.get('outstanding') or '')
        src = [f for f in cnt if PAT.search(str(f.get('source') or ''))]
        if src or NOTE.search(ex):
            n += 1; print(os.path.basename(fp)[:5], '|', d.get('name'), '| route', d.get('route'), '|', [(f.get('metric'), f.get('usd_m'), f.get('kind'), str(f.get('source'))[:60]) for f in cnt][:3], '|', ex[:230])
print('records to look at:', n)
