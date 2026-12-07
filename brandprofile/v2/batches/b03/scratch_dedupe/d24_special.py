import json,sys
S={
("Aditya Birla Insulators","Aditya Birla Group"):("SUBSIDIARY","Aditya Birla Group company"),
("Allystar","Allystar Technology"):("SAME","same Shenzhen GNSS chip designer"),
("Amartha Financial","Amartha"):("SAME","same Indonesian microlender, amartha.com"),
("Calyxo, Inc.","Calyxo"):("SAME","same US kidney-stone device maker"),
("Cypress Creek Renewables","Cypress Creek Energy"):("SAME","research record lists Cypress Creek Energy as alias; same EQT-owned US solar developer"),
("Doğuş İnşaat ve Ticaret A.Ş.","Doğuş Group"):("SUBSIDIARY","construction arm of Doğuş Group"),
("Elemental Holding","Elemental Battery Metals"):("PARENT","Elemental Battery Metals described as part of the Elemental group"),
("Hana Bank","KEB Hana Bank"):("SAME","KEB Hana Bank is Hana Bank's former name"),
("Hana Bank","Hana Securities"):("DIFFERENT","sister companies in Hana Financial Group, not the same company"),
("Lantmännen Unibake","Lantmännen"):("SUBSIDIARY","bakery division of Lantmännen"),
("Lead School","LEAD"):("SAME","same Mumbai school edtech (LEAD Group)"),
("NET-A-PORTER","Yoox Net-a-Porter Group"):("SUBSIDIARY","NET-A-PORTER is a YNAP brand"),
("Navi Technologies","Navi"):("SAME","same Bengaluru fintech, navi.com"),
("Ode with Anthropic","Anthropic"):("SUBSIDIARY","AI services company formed by Anthropic with investors; ownership share not confirmed"),
("Ola","Ola Consumer"):("SAME","Ola Consumer is the company behind the Ola ride-hailing app"),
("Perplexity","Perplexity AI"):("SAME","same AI search company"),
("Piramal Realty","Piramal Group"):("SUBSIDIARY","real estate arm of Piramal Group"),
("Reliance Brands Limited","Reliance Retail"):("SUBSIDIARY","Reliance Brands is a Reliance Retail subsidiary"),
("Supermercados Peruanos S.A.","Supermercados Peruanos"):("SAME","same Peruvian supermarket operator"),
("Generali Investments","Generali Central Insurance"):("DIFFERENT","sister companies in Generali group, not the same company"),
("Hitachi Solutions","Hitachi Energy"):("DIFFERENT","sister Hitachi subsidiaries, different businesses"),
("Hitachi Systems","Hitachi Energy"):("DIFFERENT","sister Hitachi subsidiaries, different businesses"),
("BoCom Leasing","BOCOM International"):("DIFFERENT","sister subsidiaries of Bank of Communications"),
("NH NongHyup Life","NongHyup Bank"):("DIFFERENT","sister companies in NongHyup Financial Group"),
("Multiva Casa de Bolsa","Banco Multiva"):("DIFFERENT","sister companies in Grupo Financiero Multiva"),
("POSCO FLOW","POSCO International"):("DIFFERENT","sister POSCO group companies, logistics vs trading"),
("Nesma United Industries","Nesma & Partners"):("DIFFERENT","separate Saudi companies; Nesma & Partners is jointly owned contractor"),
("Pacific SOGO","Sogo & Seibu"):("DIFFERENT","Taiwanese department store operator separate from Japan's Sogo & Seibu"),
("Hema Endüstri","HEMA"):("DIFFERENT","Turkish auto-parts maker vs Dutch retailer"),
("Nizam Alam Group","Alam Group"):("DIFFERENT","Pakistani apparel group vs Ugandan conglomerate"),
("Czarnowski Collective","Collective"):("DIFFERENT","exhibit agency vs US freelancer finance platform"),
("Switch Mobility","Switch"):("DIFFERENT","Indian EV bus maker vs US data-centre company"),
("MSP Sports Capital","MSP Capital"):("DIFFERENT","US sports investor vs UK lender in Poole"),
("Pathfinder Group","Pathfinder"):("DIFFERENT","Pakistani security group vs Dubai AI firm"),
("Riverside","Riverside Investment & Development"):("DIFFERENT","Israeli software vs Chicago property developer"),
("Elevate","Elevate Brands"):("DIFFERENT","brain-training app vs Amazon brand aggregator"),
("Elevate","Elevate Credit"):("DIFFERENT","brain-training app vs US subprime lender"),
("Expo City Dubai","Dubai Holding"):("DIFFERENT","government-owned Expo site, not a Dubai Holding unit"),
("Oita Toyota","Toyota Industries"):("DIFFERENT","Toyota car dealer vs Toyota Industries (forklifts, looms)"),
("Distribuidora Toyota S.A.S.","Toyota Industries"):("DIFFERENT","Colombian Toyota distributor vs Toyota Industries"),
("Locus","Locus Robotics"):("DIFFERENT","Indian logistics software vs US warehouse robotics"),
("Wings Brand Activations(I) Pvt. Ltd.","Wings Group"):("DIFFERENT","Indian promotions agency vs a different Wings Group"),
}
out=open("dec_master_13.jsonl","a")
n=0
for line in open("pairs_new.txt"):
    if not line.strip(): continue
    p=[x.strip() for x in line.split("|")]
    a,b=p[0],p[1]
    d,w=S.get((a,b),("DIFFERENT",f"unrelated companies sharing a word ({p[3] or 'country unknown'} {p[4]} vs existing)"))
    out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+"\n"); n+=1
out.close()
used=set(S)
pairs={tuple(x.strip() for x in l.split("|")[:2]) for l in open("pairs_new.txt") if l.strip()}
print(n, "unmatched specials:", used-pairs)
