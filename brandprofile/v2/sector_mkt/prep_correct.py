"""prep_correct.py <n per file>   (system python): after the checkers have written z_mkt_*.jsonl, pairs every checked record with
its check lines and writes cin_mkt_<x>.jsonl and prompts/c_mkt_<x>.txt for a corrector (no web) that writes c_mkt_<x>.jsonl, the
corrected full records. Only companies with a "done" line and no corrected record yet are taken."""
import glob, json, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from register import norm
per = int(sys.argv[1])
def jl(p):
    out = []
    for l in open(p, encoding='utf-8', errors='replace'):
        if l.strip().startswith('{'):
            try: out.append(json.loads(l))
            except Exception: pass
    return out
recs = {}
for p in sorted(glob.glob(os.path.join(HERE, 'm[0-9][0-9]_*.jsonl'))):
    for d in jl(p):
        if d.get('name'): recs[norm(d['name'])] = d
checks = collections.defaultdict(list)
for p in sorted(glob.glob(os.path.join(HERE, 'z_mkt_*.jsonl'))):
    for x in jl(p):
        if x.get('name'): checks[norm(x['name'])].append(x)
have = set()
for p in glob.glob(os.path.join(HERE, 'cin_mkt_*.jsonl')):
    for x in jl(p): have.add(norm(x['record']['name']))
todo = [(recs[k], v) for k, v in checks.items() if k in recs and k not in have and any(x.get('field') == 'done' for x in v)]
clean = [d['name'] for d, v in todo if not any(x.get('verdict') for x in v)]
start = len(glob.glob(os.path.join(HERE, 'cin_mkt_*.jsonl')))
print('checked companies to correct', len(todo), '| with no flagged claim', len(clean), '| checked but no record matched', [v[0]['name'] for k, v in checks.items() if k not in recs][:20])
for i in range(0, len(todo), per):
    part = todo[i:i + per]; k = f'mkt_{start + i // per + 1:02d}'
    with open(os.path.join(HERE, f'cin_{k}.jsonl'), 'w', encoding='utf-8') as f:
        for d, v in part: f.write(json.dumps({'record': d, 'checks': v}, ensure_ascii=False) + '\n')
    open(os.path.join(HERE, 'prompts', f'c_{k}.txt'), 'w', encoding='utf-8').write(f"""KEY: c_{k} (apply an independent check to research records; an editing task: NO web access is needed or allowed)
Today is 1 December 2026.

/home/user/rg42/brandprofile/v2/sector_mkt/cin_{k}.jsonl has {len(part)} lines. Each line: "record" (a research record on a marketing or
cloud-communications technology company, written today) and "checks" (what an independent checker found when it opened the pages the record
cites: lines with a "verdict" are claims that are wrong, outdated or not on the cited page, with "correct" = what the page says;
the line with "field": "done" gives the count of claims checked and confirmed).

Write /home/user/rg42/brandprofile/v2/sector_mkt/c_{k}.jsonl: one line per company, the FULL record with the corrections applied and
nothing else changed. Work with a small Python script that loads each record and edits fields, so nothing is retyped or lost. Rules:
1. Never add a fact that is not already in the record or in a check's "correct" text. No web tools. Do not polish or rewrite text
   the checker did not flag.
2. `sponsorships`: a deal the checker found ended, a one-off past event, or absent from the page is REMOVED from `sponsorships`.
   If it ended or was a one-off, record it in one sentence: in `motorsport_links` when it concerns motorsport, otherwise in a new
   string field `past_sponsorships` (with the year). A deal the page confirms but whose terms, end date or exact title are not on
   the page STAYS, with what is unconfirmed added to `outstanding`. A deal the checker confirmed stays as corrected.
3. `fin`: a wrong value is corrected to what the page says (value_orig, usd_m at the checker's figure, period, kind "reported",
   source = the checker's source). A figure the checker could not find on any page, or that rests on a search summary, gets
   `"kind": "estimated"` and `"source": "search snippet of <the url>"`, unless its source is a market-data row or site
   (companiesmarketcap.com, stockanalysis.com, the user's public-company workbook): those stay as they are. A figure that is real
   but mislabelled (operating profit called EBITDA) keeps its metric but says exactly what it is in `value_orig`.
4. `alt_indicators`, `mkt_products`, `flagship_products`, `mkt_share`, `key_customers`, `motorsport_links`, `signals`, `distress`,
   `compliance`: remove the specific item the checker did not find on the page; if the check says another page supports it, keep it
   with that page as the source; correct an item the checker corrected. If `mkt_products` would be left empty, keep the best item
   the checker CONFIRMED or did not flag.
5. `listing`, `ownership_type`, `parent_*`, `pe_swf_owner`: correct what the checker corrected (a company found to be listed itself
   gets `"listing": {{"status": "listed", ...}}` with the ticker and exchange the check gives, and `"ownership_type": "listed company"`;
   a company found to have been bought or taken private gets the new owner). An owner the checker could not find on a page stays,
   with "owner not confirmed on a page" added to `outstanding`.
6. A check line with "field": "f1" (a CURRENT Formula 1 deal): add a string field `"f1_current": "<the deal and the source>"` and
   put the same sentence at the start of `motorsport_links`.
7. Add `"checked": "2026-12-01"` and `"check_summary"`: one sentence: how many claims were checked and confirmed (from the "done"
   line) and the main corrections you applied. Lower `conf` by one step (high to medium, medium to low) when more than a third of
   the claims were flagged.
8. Every line must parse as JSON. Keep the record's `name` exactly as it is.

Final report: under 80 words: records written, and anything you could not apply.
""")
    print(k, len(part), [d['name'] for d, v in part])
