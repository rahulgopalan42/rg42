import json,sys
special={
("Intersport","Sport Holding (Sport 1, Intersport Norway, Anton Sport, Bergans)"):("DIFFERENT","Swiss Intersport International vs a Norwegian retailer running Intersport stores as franchisee"),
("Panasonic Automotive Systems","Panasonic Connect"):("DIFFERENT","separate Panasonic group companies (siblings), neither owns the other"),
("Janus Henderson Investors","Henderson Group"):("DIFFERENT","second is the Northern Ireland SPAR grocery wholesaler (henderson-group.com), not the asset manager"),
("Groupe Bernard Hayot","Groupe Bernard"):("DIFFERENT","Caribbean conglomerate vs Lyon car dealer group (groupe-bernard.fr)"),
("St Michel","Groupe Michel"):("DIFFERENT","biscuit maker vs Charente-Maritime car dealer group"),
("Hedin Mobility Group","Hedin Construction"):("DIFFERENT","sister companies: Hedin Construction (ex Tuve Bygg) is owned by Hedin Group since 2022, not by Hedin Mobility"),
("I.A. Hedin Bil","Hedin Construction"):("DIFFERENT","car dealer vs builder; both under Hedin Group (sisters), neither owns the other"),
("Grupo Muffato","Irmãos Muffato S.A."):("SAME","Irmãos Muffato S.A. is the legal entity of the Brazilian supermarket Grupo Muffato"),
("Otsuka Pharmaceutical","Otsuka Pharmaceutical Factory"):("DIFFERENT","separate Otsuka Holdings companies (siblings)"),
("Sport Holding (Sport 1, Intersport Norway, Anton Sport, Bergans)","Bergans"):("PARENT","research record: Bergans owned by Sport Holding AS since 2021"),
("Jimin Kexin (江西济民可信集团 / 江西济民可信药业)","Jiangxi Jimin Kexin Group"):("SAME","same Jiangxi pharma group, Chinese and English names"),
("1919 (壹玖壹玖酒类平台科技)","1919 Wines & Spirits"):("SAME","Chinese 1919 liquor retail chain and its English name"),
("1919 (壹玖壹玖酒类平台科技)","1919 Investment Counsel"):("DIFFERENT","Chinese liquor retailer vs US wealth adviser"),
("Human Interest Advisors","Human Interest"):("SAME","same brand and website humaninterest.com; the adviser entity of Human Interest"),
("Cerdia","Cerdia International"):("SAME","same Swiss cellulose acetate company"),
("Jumei International","Jumei"):("SAME","same Chinese cosmetics e-commerce company"),
("Annapurna Finance Pvt. Ltd.","Annapurna Finance"):("SAME","same Indian lender, legal suffix only"),
("High Rise Financial LLC","High Rise Financial"):("SAME","same US company, legal suffix only"),
("ProBio","ProBio Inc. (GenScript ProBio)"):("SAME","probiocdmo.com is GenScript ProBio's CDMO"),
("Profectus Capital Pvt. Ltd","Profectus Capital"):("SAME","same Indian lender, legal suffix only"),
("Vistaar Financial Services","Vistaar Finance"):("SAME","same Indian lender (Vistaar Financial Services trades as Vistaar Finance)"),
("McNeill Hotel Company","McNeill Hotel"):("SAME","same US hotel company"),
("Ingalls & Snyder","Ingalls Investment Management"):("SAME","ingalls.net: IIM is the advisory entity under the Ingalls & Snyder brand (I&S Group)"),
("Axonic Capital","Axonic Insurance"):("PARENT","axonicinsurance.com says it is rooted in the backing of Axonic Capital"),
("Associated Wholesale Grocers","Associated Grocers, Inc."):("DIFFERENT","Kansas City co-op vs Baton Rouge co-op (agbr.com)"),
("Hershey Creamery Company (Hershey's Ice Cream)","Hershey Entertainment & Resorts"):("DIFFERENT","independent ice cream maker vs Hershey Trust resorts company"),
("Kverneland Group","Kverneland Bil"):("DIFFERENT","farm machinery maker vs car dealer"),
("Octopus Deploy","Deploy"):("DIFFERENT","Australian software vs UK water tank maker"),
("Octopus Deploy","Octopus Australia"):("DIFFERENT","DevOps software vs investment/energy group"),
("Odyssey Logistics","Odyssey Investment Partners"):("DIFFERENT","logistics firm vs PE firm; not on its listed portfolio"),
("Beam Mobility","Beam"):("DIFFERENT","Singapore scooter operator vs a US company named Beam"),
("Orchard","Orchard Global Asset Management"):("DIFFERENT","US home brokerage (orchard.com) vs hedge fund"),
("Alfa Global","Alfa Colombia"):("DIFFERENT","Bosnian firm vs Colombian tile maker Alfagres"),
("Constellation Insurance (Constellation Investments)","Constellation Wealth Advisors"):("DIFFERENT","Cincinnati insurer vs wealth adviser (quadrantwealth.com)"),
("Incolmotos Yamaha","Yamaha Motor Finance"):("DIFFERENT","Colombian Yamaha licensee vs US Yamaha finance arm; no ownership link"),
("Freeman Spogli","Freeman"):("DIFFERENT","PE firm vs events company"),
}
out=open('dec_within_08.jsonl','a')
n=0
for line in open('within_08',encoding='utf-8'):
    p=[x.strip() for x in line.rstrip('\n').split('|')]
    if len(p)<7: continue
    a,ca,b,cb=p[1],p[2],p[4],p[5]
    d,w=special.get((a,b),("DIFFERENT",f"unrelated firms sharing a word ({ca or 'n/a'} vs {cb or 'n/a'}, different business)"))
    out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+"\n"); n+=1
print(n)
