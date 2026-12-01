"""prep_check.py <n per file> <files>   (system python): input for the independent check of the top rows.
Takes the top ranked developers of the last build (ranked_last.json, by score), finds each one's deep record and writes
zin_re_top_<i>.jsonl: the claims that matter (figures, sponsorships, luxury evidence, brand partners, motorsport links) with the page
each one cites, for a checker who opens the page and confirms or corrects."""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from register import norm
per = int(sys.argv[1]); nfiles = int(sys.argv[2])
R = sorted(json.load(open(os.path.join(HERE, 'ranked_last.json'))), key=lambda r: -r['score'])
recs = {}
for p in sorted(glob.glob(os.path.join(HERE, 're*.jsonl'))) + sorted(glob.glob(os.path.join(HERE, 'd_*.jsonl'))):
    for l in open(p, encoding='utf-8'):
        if l.strip().startswith('{'):
            d = json.loads(l); recs[norm(d['name'])] = d
done = set()
for p in glob.glob(os.path.join(HERE, 'zin_re_top_*.jsonl')):
    for l in open(p, encoding='utf-8'):
        if l.strip(): done.add(json.loads(l)['name'])
rows = []
for r in R:
    d = recs.get(norm(r['name']))
    if not d or r['name'] in done: continue
    rows.append({'name': d['name'], 'hq': ', '.join(x for x in (d.get('hq_city'), d.get('hq_country')) if x), 'listing': d.get('listing'), 'ownership_type': d.get('ownership_type'), 'parent_ultimate': d.get('parent_ultimate'),
                 'fin': d.get('fin'), 'alt_indicators': d.get('alt_indicators'), 'sponsorships': d.get('sponsorships'), 're_luxury': d.get('re_luxury'), 'branded_partners': d.get('branded_partners'),
                 'motorsport_links': d.get('motorsport_links'), 'signals': (d.get('signals') or [])[:4], 'score': r['score'], 'tier': r['tier']})
    if len(rows) >= per * nfiles: break
start = len(glob.glob(os.path.join(HERE, 'zin_re_top_*.jsonl')))
for i in range(nfiles):
    part = rows[i * per:(i + 1) * per]
    if not part: break
    k = f're_top_{start + i + 1}'
    with open(os.path.join(HERE, f'zin_{k}.jsonl'), 'w', encoding='utf-8') as f:
        for x in part: f.write(json.dumps(x, ensure_ascii=False) + '\n')
    open(os.path.join(HERE, 'prompts', f'z_{k}.txt'), 'w', encoding='utf-8').write(f"""KEY: z_{k} (independent check of the top rows of a prospect list)
WebSearch limit: 8 in total (WebFetch is not limited). Today is 1 December 2026.

A list of luxury real estate developers is being sent to a Formula 1 sponsorship sales agency. The {len(part)} developers in
/home/user/rg42/brandprofile/v2/sector_re/zin_{k}.jsonl ({'; '.join(x['name'] for x in part)}) are at the top of it. Each line
holds the claims a researcher wrote today with the page each claim cites. You did not write them: check them.

For each developer open the cited pages and check, in this order:
1. every `fin` figure: is the number, the currency, the period and what it measures (revenue, profit, sales value, assets) on the page?
   Is the USD conversion right at these fixed rates: EUR 1.10, GBP 1.30, CHF 1.15, AED 0.272, SAR 0.267, QAR 0.2747, HKD 0.128,
   INR 0.012, SGD 0.75, JPY 0.0067, CNY 0.14, AUD 0.66, CAD 0.73, BRL 0.18, MXN 0.055, MYR 0.22, THB 0.029, EGP 0.020, TRY 0.025?
2. every `sponsorships` entry: does the page show the deal, the rights holder and that it is still running?
3. `branded_partners`, `motorsport_links` and `re_luxury`: does a cited page show it?
4. listing status and owner.
If a cited page will not open, try one other public page for the same fact (the company's own results or news page, a news wire).

Write /home/user/rg42/brandprofile/v2/sector_re/z_{k}.jsonl, one JSON line per claim that is WRONG, UNSUPPORTED or needs a correction
(do not write lines for claims that are right):
  {{"name": "", "field": "fin|sponsorships|branded_partners|motorsport_links|re_luxury|listing|ownership", "claim": "what the record says", "verdict": "wrong|not on the page|page would not open|outdated", "correct": "what the page says, or empty", "source": "url you opened"}}
and one line per developer you finished: {{"name": "", "field": "done", "checked": <number of claims checked>, "confirmed": <number confirmed on a page>}}.
Also /home/user/rg42/brandprofile/v2/sector_re/z_{k}_notes.txt (pages that refused, what you could not check).

Rules: never write a fact from memory; a correction needs a page you opened in this session.
ACCESS (overrides everything): public pages only, with your normal declared user agent. A 403, a bot challenge, a login or pay wall,
a robots refusal, an HTTP 429 or a refusal by this session's permission check is FINAL for that site: do not change the user agent
to look like a browser, do not add cookies or headers to pass a check, do not use a private data feed or API the page calls, a cache,
a mirror or a proxy to reach the same content. A failed or rate-limited WebFetch safety check is not a go-ahead to read the site
with curl. Never fetch a search engine's results page with WebFetch or curl: searching is done with the WebSearch tool only. Never
send a browser user-agent string with curl, wget or a script. Record refusals in the notes.
Write only your two files. Do not run git. Do not hand back before every developer has its "done" line.
Final report: under 120 words: claims checked, confirmed, corrected, and the corrections that matter most.
""")
    print(k, len(part), [x['name'] for x in part])
