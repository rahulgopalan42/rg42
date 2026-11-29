import json,sys
src=open('fb_contacts.py').read().split("if __name__ == '__main__':")[0]
exec(src)
S=load(SF,{}); ENR=load(EF,{})
want=sys.argv[1:]; bl=brands(); tot=0; zero=[]
for b in bl:
    if b['user_name'] not in S: continue
    picks=choose(b,S[b['user_name']],set(ENR)); tot+=len(picks)
    if not cands_of(b,S[b['user_name']]): zero.append(b['user_name'])
    if want and not any(w.lower() in b['user_name'].lower() for w in want): continue
    if not want: continue
    print('==',b['user_name'],'|',b['domain'],'| pool',len(S[b['user_name']]['pool']),'| saved',len(keep_saved(b)),S[b['user_name']]['note'])
    for c in picks: print('    PICK',c['score'],c['fam'],'R' if c['regional'] else ' ','|',c['first_name'],c['last'],'|',c['title'])
    for c in [c for c in cands_of(b,S[b['user_name']]) if c not in picks][:3]: print('    next',c['score'],c['fam'],'R' if c['regional'] else ' ','|',c['title'])
print('brands searched',sum(1 for b in bl if b['user_name'] in S),'picks',tot,'zero',zero)
