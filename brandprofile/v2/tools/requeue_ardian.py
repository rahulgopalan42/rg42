"""requeue_ardian.py   (system python3 -I is enough; safe to run again)
h660-h667 were launched on 21 Dec with ardian.com wrongly on the held-source list (only the v17 site-map read of ardian.com was
refused; the v07 read of the Ardian portfolio page was an ordinary page read). This collects the input rows of those files whose
source is ardian.com and whose DUPS line says "held source", into batches/b03/requeue_ardian.jsonl, so they can be appended to a
queue file not yet launched (as requeue_cnpp.jsonl was)."""
import json, os
BD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'batches', 'b03')
out = os.path.join(BD, 'requeue_ardian.jsonl')
have = set()
if os.path.exists(out):
    have = {json.loads(l)['name'] for l in open(out) if l.strip()}
add, done, waiting = [], [], []
for n in range(660, 668):
    k = f'h{n}'
    dp = os.path.join(BD, f'dups_{k}_queue.jsonl'); np_ = os.path.join(BD, f'notes_{k}_queue.txt')
    if not (os.path.exists(dp) and os.path.exists(np_)):
        waiting.append(k); continue
    held = {json.loads(l)['name'] for l in open(dp) if l.strip() and 'held source' in json.loads(l).get('why', '')}
    for l in open(os.path.join(BD, f'in_{k}.jsonl')):
        r = json.loads(l)
        if r['name'] in held and 'ardian.com' in (r.get('source') or '') and r['name'] not in have:
            add.append(r); have.add(r['name'])
    done.append(k)
with open(out, 'a') as f:
    for r in add:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print('finished files read:', done, '| still running:', waiting, '| added:', [r['name'] for r in add], '| total in file:', len(have))
