"""name-overlap pairs added since the last duplicate review: appends the new master pairs to pairs.txt and writes the new
within-list pairs as within_NN files; prints the reviewer inputs it made"""
import glob, json, os, subprocess, sys
sys.path.insert(0, '/home/user/rg42/brandprofile/v2')
import build as B, fuzzy as F
from register import norm
sd = '/home/user/rg42/brandprofile/v2/batches/b03/scratch_dedupe'
dec = set()
for fp in glob.glob(os.path.join(sd, 'dec_*.jsonl')):
    for x in B.read_jsonl(fp):
        if isinstance(x, dict): dec.add((norm(B.clean(x.get('a'))), norm(B.clean(x.get('b')))))
old_master = set()
for l in open(os.path.join(sd, 'pairs.txt'), encoding='utf-8'):
    p = [x.strip() for x in l.split(' | ')]
    if len(p) >= 6: old_master.add((norm(p[0]), norm(p[1])))
new = [r for r in sorted(F.run('b03')) if (norm(r[0]), norm(r[1])) not in old_master and (norm(r[0]), norm(r[1])) not in dec]
with open(os.path.join(sd, 'pairs_new.txt'), 'w', encoding='utf-8') as f:
    for r in new: f.write(' | '.join(r) + '\n')
with open(os.path.join(sd, 'pairs.txt'), 'a', encoding='utf-8') as f:
    for r in new: f.write(' | '.join(r) + '\n')
print('new pairs against the master and delivered batches:', len(new))
old_within = set()
for fp in glob.glob(os.path.join(sd, 'within_[0-9][0-9]')):
    for l in open(fp, encoding='utf-8'):
        p = [x.strip() for x in l.split(' | ')]
        if len(p) >= 7: old_within.add(tuple(sorted([norm(p[1]), norm(p[4])])))
os.rename(os.path.join(sd, 'within.txt'), os.path.join(sd, 'within_prev.txt'))
subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'within.py')], check=True, stdout=subprocess.DEVNULL)
neww = []
for l in open(os.path.join(sd, 'within.txt'), encoding='utf-8'):
    p = [x.strip() for x in l.split(' | ')]
    if len(p) >= 7 and tuple(sorted([norm(p[1]), norm(p[4])])) not in old_within and (norm(p[1]), norm(p[4])) not in dec and (norm(p[4]), norm(p[1])) not in dec: neww.append(l)
n0 = len(glob.glob(os.path.join(sd, 'within_[0-9][0-9]'))); per = int(sys.argv[1]) if len(sys.argv) > 1 else 450; made = []
for i in range(0, len(neww), per):
    name = f'within_{n0 + i // per:02d}'; open(os.path.join(sd, name), 'w', encoding='utf-8').writelines(neww[i:i + per]); made.append((name, len(neww[i:i + per])))
print('new pairs inside the list:', len(neww), made)
