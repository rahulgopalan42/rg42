import json,sys
base='/home/user/rg42/brandprofile/v2/batches/b03/scratch_dedupe'
idx=json.load(open(base+'/d31/idx.json'))
f,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
def info(n):
    rs=idx.get(n,[])
    best=[r for r in rs if r['d'] and r['w']] or [r for r in rs if r['d']] or rs
    if not best: return '??'
    r=best[0]
    ws=sorted(set(x['w'] for x in rs if x['w']))
    return f"{ws[:2]} {r['c']}/{r['s']}/{r['ss'][:40]} :: {r['d'][:160]} || par:{(r['pi'] or '')[:60]}/{(r['pu'] or '')[:60]}"
for i,l in enumerate(open(f'{base}/{f}'),1):
    if a<=i<=b:
        p=[x.strip() for x in l.split('|')]
        print(f"{i}. {p[1]} ({p[2]}) <> {p[4]} ({p[5]})\n   A {info(p[1])}\n   B {info(p[4])}")
