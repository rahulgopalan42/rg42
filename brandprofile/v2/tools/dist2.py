import sys, collections, statistics
sys.path.insert(0, '/home/user/rg42/brandprofile/v2')
import build as B, score as S
D = B.load(None); Q, W, I, tab = B.classify(D['recs'])
chk = [d for d in Q if str(d.get('signals_checked') or '').lower() == 'yes']; un = [d for d in Q if d not in chk]
print('ranked research', len(Q), '| news read', len(chk), '| not read', len(un))
def band(t): return '75+' if t >= 75 else '70-74' if t >= 70 else '65-69' if t >= 65 else '55-64' if t >= 55 else '35-54' if t >= 35 else '<35'
for name, L in (('news read', chk), ('not read', un)):
    c = collections.Counter(band(d['A']['total']) for d in L); print(name, dict(sorted(c.items())))
    for k in ('fin', 'fit', 'intent', 'access'): print('   mean', k, round(statistics.mean(d['A'][k] for d in L), 1), 'max', max(d['A'][k] for d in L))
ns = collections.Counter(min(3, sum(1 for s in (d.get('signals') or []) if isinstance(s, dict) and str(s.get('status', '')).lower() == 'confirmed')) for d in chk); print('confirmed signals per news-read company (3 = 3 or more):', dict(sorted(ns.items())))
top = sorted(chk, key=lambda d: -d['A']['total'])[:30]
for d in top[:30]: print(round(d['A']['total'], 1), d['A']['priority'], '|', B.clean(d['name'])[:28], '| fin', d['A']['fin'], 'fit', d['A']['fit'], 'intent', d['A']['intent'], 'access', d['A']['access'])
