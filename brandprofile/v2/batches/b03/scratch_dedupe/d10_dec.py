import json
D={
("ASB Capital Management","ASB Bank"):("DIFFERENT","US institutional manager (asbcm.com) vs New Zealand bank"),
("Aquarian Holdings Investment Management","Aquarian Holdings"):("SAME","same Aquarian firm, website aquarianlp.com"),
("Batik Air Malaysia","Malaysia Airlines"):("DIFFERENT","Lion Group airline vs national carrier"),
("Borusan Cat","Borusan Holding"):("SUBSIDIARY","Borusan Cat is Borusan Holding's Caterpillar dealer"),
("Böttcher (Felix Böttcher GmbH & Co. KG)","Felix"):("DIFFERENT","German roller maker vs neobank named Felix"),
("Cactus Communications","Cactus"):("DIFFERENT","Indian scholarly-services firm vs Cactus listed under France/Benelux"),
("Concord Advisory Group","Concord Group"):("DIFFERENT","US investment adviser vs India/construction Concord Group"),
("Distributie Energie Electrica Romania","Distributie Energie Electrica Romania (DEER)"):("SAME","same company, DEER is its abbreviation"),
("Dubai Real Estate Centre","Dubai Holding"):("DIFFERENT","private Dubai brokerage vs state holding"),
("ENERGO-PRO Varna","Energo-Pro"):("SUBSIDIARY","Bulgarian distribution unit of Energo-Pro group"),
("Envases","Grupo Envases Universales"):("SAME","record describes whole Envases group (92 sites, Mexican parent), i.e. Grupo Envases Universales"),
("Founder BEA Trust","Founder Group"):("DIFFERENT","majority Wuhan government; Founder Group only a 12.5% minority holder per record"),
("GA Vans","Vans"):("DIFFERENT","UK van dealer vs VF footwear brand"),
("Grupo Martí","Marti Holding"):("DIFFERENT","Mexican sports retailer vs European construction holding"),
("Hansa Borg Bryggerier","Borg"):("DIFFERENT","Norwegian brewer vs Australian building products (borgs.com.au)"),
("Havila Holding AS","Havila Kystruten"):("PARENT","Havila Holding is the main owner of Havila Kystruten"),
("Hildene Capital Management","Hildene"):("SAME","Hildene is the short name of the same firm"),
("Hilltop Securities Asset Management","Hilltop Securities"):("SUBSIDIARY","asset-management arm of Hilltop Securities"),
("Iris Software","IRIS Software Group"):("DIFFERENT","US IT services firm (irissoftware.com) vs UK accounting software group"),
("Lotte Kolson","Lotte Hotel"):("DIFFERENT","sister Lotte group companies, neither owns the other"),
("M.Y. Naghi Group","Yousuf M.A. Naghi & Sons Group"):("DIFFERENT","mynaghi.com is Mohamed Yousuf Naghi & Brothers Group; no link to Yousuf M.A. Naghi & Sons shown"),
("Navitas Life Sciences","Navitas"):("DIFFERENT","clinical research firm vs Australian education group / Navitas Semiconductor"),
("Octagon Credit Investors","Octagon"):("DIFFERENT","credit manager vs sports marketing agency"),
("One Nordic AB","Nordic Capital"):("UNSURE","no owner in record and site unreachable; could be a portfolio company"),
("Planet Pharma","Planet"):("DIFFERENT","life-sciences staffing vs payments firm weareplanet.com"),
("Pomona-gruppen","Groupe Pomona"):("DIFFERENT","Swedish family holding vs French food distributor"),
("Port of Tanjung Pelepas","Port"):("DIFFERENT","Malaysian terminal vs unrelated generic name"),
("Reliance Life Sciences","Reliance Retail"):("DIFFERENT","sister Reliance group companies, neither owns the other"),
("Swarovski Optik","Swarovski"):("SUBSIDIARY","Swarovski Optik is a company of the Swarovski group"),
("Vetco Gray Scandinavia AS","Gray"):("DIFFERENT","Norwegian oilfield equipment vs US contractor gray.com"),
("WEBER-HYDRAULIK","Weber"):("DIFFERENT","German hydraulics maker vs US Weber"),
}
out=open('dec_master_6.jsonl','w')
c={}
for l in open('pairs_new.txt'):
    p=[x.strip() for x in l.split('|')]
    if len(p)<2: continue
    a,b=p[0],p[1]
    d,w=D.get((a,b),("DIFFERENT","unrelated companies that share only a common word in the name"))
    c[d]=c.get(d,0)+1
    out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+"\n")
out.close(); print(c, sum(c.values()))
missing=[k for k in D if k not in {tuple(x.strip() for x in l.split('|')[:2]) for l in open('pairs_new.txt')}]; print(missing)
