"""Usage: ownq.py <first o number> <number of files> [per file, default 40] [--sample]     (venv python, -I)
Owner check for companies that are on the list on a ranking page alone: Chinese (or other) records with low confidence whose
owner nobody verified ("requires verification", or "privately held group" taken from the ranking's title) and whose sources are
all ranking pages. On 29 Nov 2026 a researcher (h145) checked six such rows and found three were plants of listed groups.
Writes batches/b03/in_oNN.jsonl and prompts/oNN_owner.txt and puts the keys at the head of pending.txt. --sample: draw the rows
evenly across the whole set (every k-th by name) instead of in order, to measure the error rate before checking everything.
A company already in an in_o file or with a ver_o line is not queued again. Results (ver_oNN.jsonl) are merged by build.patches."""
import glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import build as B
from register import norm
BD = os.path.join(H, 'batches', 'b03')
RANK = re.compile(r'cnpp\.cn|finance\.sina\.com\.cn/zt_d|acfic|maigoo|phb123|hurun|coki\.jp|top ?100|top ?500|百强|500强', re.I)

def main(first, nfiles, per=40, sample=False):
    D = B.load(None); recs = [d for d in D['recs'] if not d.get('_discovery_only') and d['_batch'] == 'b03']
    done = set()
    for fp in glob.glob(os.path.join(BD, 'in_o[0-9]*.jsonl')) + glob.glob(os.path.join(BD, 'ver_o*.jsonl')):
        for x in B.read_jsonl(fp):
            if isinstance(x, dict) and B.clean(x.get('name')): done.add(norm(B.clean(x['name'])))
    L = []
    for d in recs:
        nm = B.clean(d['name']); srcs = [str(s) for s in (d.get('sources') or [])]
        if norm(nm) in done or not srcs or not all(RANK.search(s) for s in srcs): continue
        if B.clean(d.get('conf')).lower() != 'low': continue
        if B.clean(d.get('ownership_type')).lower() not in ('requires verification', 'privately held group', ''): continue
        fig = '; '.join(B.clean(f.get('value_orig'))[:140] for f in (d.get('fin') or [])[:1])
        L.append({'name': nm, 'aliases': d.get('aliases') or [], 'hq_country': B.clean(d.get('hq_country')), 'hq_city': B.clean(d.get('hq_city')),
                  'sector': B.clean(d.get('sector')), 'desc': B.clean(d.get('desc'))[:240], 'ranking_figure': fig, 'ranking_page': srcs[0],
                  'ownership_type': B.clean(d.get('ownership_type')), 'file': d['_cluster']})
    L.sort(key=lambda x: norm(x['name'])); total = len(L)
    if sample and total > nfiles * per:
        k = total / float(nfiles * per); L = [L[int(i * k)] for i in range(nfiles * per)]
    T = open(os.path.join(H, 'tools', 'owner_prompt.txt'), encoding='utf-8').read(); new = []
    for i in range(nfiles):
        part = L[i * per:(i + 1) * per]
        if not part: break
        key = f'o{first + i:02d}_owner'
        with open(os.path.join(BD, f'in_o{first + i:02d}.jsonl'), 'w', encoding='utf-8') as f:
            for x in part: f.write(json.dumps(x, ensure_ascii=False) + '\n')
        open(os.path.join(BD, 'prompts', key + '.txt'), 'w', encoding='utf-8').write(T.replace('oNN', f'o{first + i:02d}'))
        new.append(key); print(key, len(part), 'companies | first:', part[0]['name'])
    pp = os.path.join(BD, 'pending.txt'); pend = [l.strip() for l in open(pp) if l.strip()]
    open(pp, 'w').write('\n'.join(new + pend) + '\n')
    by = {}
    for x in L: by[x['hq_country']] = by.get(x['hq_country'], 0) + 1
    print('rows of this kind on the list:', total, '| queued now:', min(total, nfiles * per) if sample else sum(1 for _ in new) and min(total, nfiles * per), '| by country (queued):', by)

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    main(int(a[0]), int(a[1]), int(a[2]) if len(a) > 2 else 40, '--sample' in sys.argv)
