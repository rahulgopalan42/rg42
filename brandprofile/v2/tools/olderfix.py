"""olderfix.py      (venv python, -I)   Repair after the register incident of 29 Nov 2026 18:52-19:05 UTC (see launch_log.md).
Finds lines in dups_h*.jsonl whose reason is that check.py called the name delivered in the "older" set (that answer was wrong:
older-sheet names are eligible), takes those lines out and prints the names that have no record in a main or watch file, as
lead lines for a re-queue file. Safe to run again: it only touches lines with that reason."""
import collections, glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import build as B
from register import norm
bd = os.path.join(H, 'batches', 'b03'); inp = {}; main = set()
for f in glob.glob(bd + '/in_h[0-9]*.jsonl'):
    for d in B.read_jsonl(f):
        if isinstance(d, dict) and d.get('name'): inp.setdefault(norm(B.clean(d['name'])), d)
for f in glob.glob(bd + '/h[1-9][0-9]*_queue.jsonl') + glob.glob(bd + '/watch_h[1-9][0-9]*_queue.jsonl'):
    for d in B.read_jsonl(f):
        if isinstance(d, dict) and d.get('name'): main.add(norm(B.clean(d['name'])))
req = []; drop = collections.Counter()
again = set()                                             # names already put in a re-queue file
for f in glob.glob(bd + '/in_h10[6-9].jsonl'):
    for d in B.read_jsonl(f):
        if isinstance(d, dict) and d.get('name'): again.add(norm(B.clean(d['name'])))
for f in sorted(glob.glob(bd + '/dups_h[4-9][0-9]_queue.jsonl')):         # the files that ran during the incident; not the re-queue files
    L = [l for l in open(f, encoding='utf-8') if l.strip()]; out = []
    for l in L:
        try: d = json.loads(l)
        except Exception: out.append(l); continue
        why = ' '.join(str(v) for k, v in d.items() if k != 'name') if isinstance(d, dict) else ''
        if isinstance(d, dict) and d.get('name') and re.search(r'(?i)deliver', why) and re.search(r'(?i)\bolder\b', why):
            k = norm(B.clean(d['name'])); drop[os.path.basename(f)] += 1
            if k not in main and k not in again:
                again.add(k)
                src = inp.get(k) or inp.get(norm(B.clean(d.get('input_name') or '')))
                req.append((d['name'], src))
            continue
        out.append(l)
    if len(out) != len(L): open(f, 'w', encoding='utf-8').write(''.join(out))
print('dups lines taken out:', dict(drop)); print('to research again:', [r[0] for r in req])
if len(sys.argv) > 1 and req:
    with open(sys.argv[1], 'a', encoding='utf-8') as f:
        for n, s in req:
            if s: f.write(json.dumps(s, ensure_ascii=False) + '\n')
    print('appended to', sys.argv[1])
