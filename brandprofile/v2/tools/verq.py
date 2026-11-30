"""Usage: verq.py <first w number> <number of files> [per file, default 35]     (venv python, -I)
Queues the companies whose place on the list rested on an unverified figure (a Clay bracket, a Failory total, a figure with no
page: score.unverified_figure) for a verification look: batches/b03/in_wNN.jsonl and prompts/wNN_verify.txt, and puts the keys in
pending.txt after every second line at the head. First the companies the rule moves to Verification Required, then those that stay
on indicators of scale alone (Route C, no tier). A company already in an in_w file or with a ver_ line is not queued again.
Results (ver_wNN.jsonl) are merged by build.patches / apply_patch; brief: brief_verify.md."""
import glob, json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import build as B, score as S
from register import norm
BD = os.path.join(H, 'batches', 'b03')
def main(first, nfiles, per=35):
    D = B.load(None); recs = [d for d in D['recs'] if not d.get('_discovery_only') and d['_batch'] in ('b01', 'b03')]
    done = set()
    for fp in glob.glob(os.path.join(BD, 'in_w[0-9]*.jsonl')) + glob.glob(os.path.join(BD, 'ver_w*.jsonl')):
        for x in B.read_jsonl(fp):
            if isinstance(x, dict) and B.clean(x.get('name')): done.add(norm(B.clean(x['name'])))
    S.STRICT = False; S.OWN_ESTIMATE = False; before = {id(d): S.assess(d) for d in recs}; S.STRICT = True; S.OWN_ESTIMATE = True   # also the companies that rested on a researcher's own inferred figure (30 Nov)
    L = []
    for d in recs:
        a = before[id(d)]; b = S.assess(d); ld = S.leads(d)
        if not ld or norm(B.clean(d['name'])) in done: continue
        if a['conf'] == 'Unverified capacity': continue                      # was on Verification Required already: the ordinary queues handle it
        if b['conf'] == 'Unverified capacity': grp = 0
        elif (a['route'], a['tier']) != (b['route'], b['tier']): grp = 1
        else: continue
        k, v, o, src = ld[0]
        L.append((grp, -a['total'], B.clean(d['name']).lower(), {'name': B.clean(d['name']), 'website': B.clean(d.get('website')), 'hq_country': B.clean(d.get('hq_country')), 'sector': d['sector'],
                  'desc': B.clean(d.get('desc'))[:240], 'lead': f"{S.LABEL.get(k, k)} about USD {v:,.0f}M ({B.clean(o)[:80]})", 'ownership_type': B.clean(d.get('ownership_type')), 'parent_immediate': B.clean(d.get('parent_immediate'))}))
    L.sort(key=lambda t: t[:3]); print('to verify:', len(L), '| would move to Verification Required:', sum(1 for t in L if t[0] == 0), '| stay on indicators only:', sum(1 for t in L if t[0] == 1))
    keys = []
    for i in range(nfiles):
        part = L[i * per:(i + 1) * per]
        if not part: break
        n = first + i; key = f'w{n:02d}_verify'
        with open(os.path.join(BD, f'in_w{n:02d}.jsonl'), 'w', encoding='utf-8') as f:
            for t in part: f.write(json.dumps(t[3], ensure_ascii=False) + '\n')
        open(os.path.join(BD, 'prompts', key + '.txt'), 'w', encoding='utf-8').write(
            f"Batch 3 researcher under the fourth instruction of 29 Nov 2026 (Formula 1 sponsorship prospects, non-public companies). KEY: {key}. MODE: verify. Work in /home/user/rg42/brandprofile. "
            f"Read v2/brief_verify.md and follow it exactly (v2/brief_signals.md points 2 to 4 for the news part). INPUT v2/batches/b03/in_w{n:02d}.jsonl (every line). OUTPUT v2/batches/b03/ver_w{n:02d}.jsonl "
            f"(one JSON line per company, appended as you go). WebSearch limit 4, otherwise WebFetch only. Write only your OUTPUT file; scratch only in v2/batches/b03/scratch_w{n:02d}/; do not save whole web pages. "
            f"Never run git. No invented facts: the `lead` in the input is a hint, never evidence. Final report under 100 words as the brief says.\n")
        keys.append(key); print(key, len(part), 'companies | first:', part[0][3]['name'])
    pp = os.path.join(BD, 'pending.txt'); pend = open(pp).read().split(); out = []; q = list(keys)
    for j, x in enumerate(pend):
        out.append(x)
        if q and j % 2 == 1: out.append(q.pop(0))
    out += q; open(pp, 'w').write('\n'.join(out) + '\n'); print('pending now', len(out), '| left to queue after this run:', max(0, len(L) - nfiles * per))
if __name__ == '__main__': main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 35)
