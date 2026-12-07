# usage: emit.py <within_file> <dec_file> <decisions_tsv>  ; tsv lines: lineno<TAB>DECISION<TAB>why
import json,sys
base='/home/user/rg42/brandprofile/v2/batches/b03/scratch_dedupe/'
lines=[[x.strip() for x in l.split('|')] for l in open(base+sys.argv[1])]
try: done=sum(1 for _ in open(base+sys.argv[2]))
except FileNotFoundError: done=0
dec={}
for l in open(sys.argv[3]):
    if not l.strip(): continue
    n,d,w=l.rstrip('\n').split('\t'); dec[int(n)]=(d,w)
assert all(v[0] in ('SAME','PARENT','SUBSIDIARY','DIFFERENT','UNSURE') for v in dec.values())
with open(base+sys.argv[2],'a') as f:
    i=done+1
    while i in dec:
        p=lines[i-1]; f.write(json.dumps({'a':p[1],'b':p[4],'decision':dec[i][0],'why':dec[i][1]},ensure_ascii=False)+'\n'); i+=1
print('written up to',i-1)
