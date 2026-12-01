"""prep_topup.py <key> [<key> ...]     (system python)
Second pass for assignments that ran without web searches (1 Dec 2026): writes tin_<key>.jsonl (the newest record of each developer
the assignment produced: the checked copy in c_re_top_*.jsonl where there is one, else the d_<key>.jsonl record) and
prompts/t_<key>.txt. The researcher writes t_<key>.jsonl (full records), which build_re.py reads last (they replace the earlier ones)."""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def jl(p):
    out = []
    for l in open(p, encoding='utf-8'):
        l = l.strip()
        if not l: continue
        try: d = json.loads(l)
        except Exception: continue
        if isinstance(d, dict) and d.get('name'): out.append(d)
    return out
newest = {}
for p in sorted(glob.glob(os.path.join(HERE, 'c_re_top_*.jsonl'))):
    for d in jl(p): newest[d['name']] = d
SEARCHES = {'d_egyaf_b': 14}
for key in sys.argv[1:]:
    rows = [newest.get(d['name'], d) for d in jl(os.path.join(HERE, key + '.jsonl'))]
    with open(os.path.join(HERE, f'tin_{key}.jsonl'), 'w', encoding='utf-8') as f:
        for d in rows: f.write(json.dumps(d, ensure_ascii=False) + '\n')
    open(os.path.join(HERE, 'prompts', f't_{key}.txt'), 'w', encoding='utf-8').write(f"""KEY: {key}
WebSearch limit: {SEARCHES.get(key, 11)} in total (WebFetch is not limited).

Read /home/user/rg42/brandprofile/v2/sector_re/brief_topup.md and do exactly what it says.
Your input is /home/user/rg42/brandprofile/v2/sector_re/tin_{key}.jsonl: {len(rows)} developers ({'; '.join(d['name'] for d in rows)}).
Write t_{key}.jsonl (the full record of each developer with your additions) and tnotes_{key}.txt in the same folder.
Today is 1 December 2026.
""")
    print(key, len(rows), '| from the checked copy', sum(1 for d in rows if d['name'] in newest), '| no sponsorship yet', sum(1 for d in rows if not d.get('sponsorships')), '| signals not read', sum(1 for d in rows if str(d.get('signals_checked')).lower() != 'yes'))
