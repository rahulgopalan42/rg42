"""Usage: ownq2.py <first p number> [per file, default 40]     (system python)
Second owner pass: the companies an owner check (ver_oNN.jsonl) left as "owner not found", with what that researcher tried, so
a second researcher can use its web searches on them. Writes batches/b03/in_pNN.jsonl and prompts/pNN_owner2.txt and puts the
keys at the head of pending.txt. Results: ver_pNN.jsonl (same shape as ver_o; merged by build.patches after the ver_o lines).
A company already in an in_p file is not queued again."""
import glob, json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BD = os.path.join(H, 'batches', 'b03')
first = int(sys.argv[1]); per = int(sys.argv[2]) if len(sys.argv) > 2 else 40
src = {}
for fp in sorted(glob.glob(os.path.join(BD, 'in_o[0-9]*.jsonl'))):
    for l in open(fp, encoding='utf-8'):
        if l.strip(): d = json.loads(l); src[d['name']] = d
done = set()
for fp in glob.glob(os.path.join(BD, 'in_p[0-9]*.jsonl')):
    for l in open(fp, encoding='utf-8'):
        if l.strip(): done.add(json.loads(l)['name'])
L = []
for fp in sorted(glob.glob(os.path.join(BD, 'ver_o[0-9]*.jsonl'))):
    for l in open(fp, encoding='utf-8'):
        if not l.strip(): continue
        d = json.loads(l)
        if str(d.get('verified')).lower().strip() != 'owner not found' or d['name'] in done or d['name'] not in src: continue
        x = dict(src[d['name']]); x['aliases'] = sorted(set((x.get('aliases') or []) + (d.get('aliases') or [])))
        x['website'] = d.get('website') or ''; x['first_pass_note'] = str(d.get('verify_note') or '')[:600]; L.append(x)
T = open(os.path.join(H, 'tools', 'owner_prompt.txt'), encoding='utf-8').read()
add = ("\nSECOND PASS: a first researcher looked at each of these companies and found no owner, in most cases because the web-search "
       "allowance ran out. `first_pass_note` in the input says which pages it tried: do not repeat those. Use a web search for every "
       "company (the legal name in the local language together with the local words for controlling shareholder, actual controller, "
       "parent company or group), open the pages the search returns, and decide as below. If the search allowance is refused, say so in "
       "your report and carry on with page reading only.\n")
T = T.replace('KEY: oNN_owner.', 'KEY: pNN_owner2.').replace('in_oNN.jsonl', 'in_pNN.jsonl').replace('ver_oNN.jsonl', 'ver_pNN.jsonl').replace('scratch_oNN/', 'scratch_pNN/')
assert 'oNN' not in T
T = T.replace('\nINPUT v2/', add + '\nINPUT v2/', 1).replace('ownership_type (unverified), file.', 'ownership_type (unverified), file, website, first_pass_note.')
new = []
for i in range(0, len(L), per):
    n = first + i // per; key = f'p{n:02d}_owner2'
    with open(os.path.join(BD, f'in_p{n:02d}.jsonl'), 'w', encoding='utf-8') as f:
        for x in L[i:i + per]: f.write(json.dumps(x, ensure_ascii=False) + '\n')
    open(os.path.join(BD, 'prompts', key + '.txt'), 'w', encoding='utf-8').write(T.replace('pNN', f'p{n:02d}'))
    new.append(key); print(key, len(L[i:i + per]))
pp = os.path.join(BD, 'pending.txt'); pend = [l.strip() for l in open(pp) if l.strip()]
open(pp, 'w').write('\n'.join(new + pend) + '\n'); print('queued', len(L), '| pending now', len(new + pend))
