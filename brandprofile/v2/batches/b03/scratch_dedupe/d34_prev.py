import json,glob,sys
prev={}
for f in glob.glob('dec_*.jsonl')+glob.glob('../../b0*/scratch_dedupe/dec_*.jsonl'):
    for l in open(f):
        try: d=json.loads(l)
        except: continue
        if 'a' in d and 'b' in d: prev[(d['a'],d['b'])]=(d['decision'],d.get('why',''),f)
fn=sys.argv[1]
n=0
for i,l in enumerate(open(fn)):
    p=[x.strip() for x in l.rstrip('\n').split('|')]
    a,b=p[1],p[4]
    r=prev.get((a,b)) or prev.get((b,a))
    if r: n+=1; print(i,'PREV',a,'|',b,r[:2])
print(n)
