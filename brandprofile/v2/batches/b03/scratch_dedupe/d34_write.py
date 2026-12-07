import json,re,sys
S={
12:("SAME","CITGO is CITGO Petroleum Corporation, the Houston refiner"),
22:("PARENT","Dymon Asia Private Equity is the PE arm of Dymon Asia Capital"),
23:("DIFFERENT","Singapore fund manager vs developer of the YAOKI lunar rover"),
27:("DIFFERENT","separate dealers: Tom Hartley Jnr (Hook Norton) vs Tom Hartley (Overseal)"),
39:("SAME","XR is the rebranded Extreme Reach ad-tech company"),
45:("SAME","Bigo Live is the app of Singapore's BIGO Technology"),
47:("DIFFERENT","Ssangyong C&E cement maker vs Ssangyong E&C builder, separate companies"),
48:("DIFFERENT","sister Shinhan Financial Group subsidiaries, neither owns the other"),
49:("DIFFERENT","sister Shinhan Financial Group subsidiaries, neither owns the other"),
50:("DIFFERENT","Shinhan Finance Vietnam belongs to Shinhan Card, not Shinhan Bank"),
51:("DIFFERENT","sister Shinhan Financial Group subsidiaries, neither owns the other"),
55:("SAME","Grupo Madero is the Curitiba company running the Madero restaurants"),
60:("PARENT","Strukton Rail Sweden is part of the Dutch Strukton group (record)"),
65:("SAME","Hy Cite Enterprises (Royal Prestige) is Hy Cite"),
67:("PARENT","Record TV is owned by Grupo Record (record)"),
68:("DIFFERENT","Italian garden-equipment maker vs Latvian plywood maker"),
72:("DIFFERENT","French car dealer group vs infrastructure fund manager"),
91:("SAME","both Eastleigh, Hampshire motor retailer Hendy (Hendy Group)"),
94:("UNSURE","Leeds dealer D.M.Keith vs West Yorkshire 'Keith Group' whose business no page established"),
101:("DIFFERENT","sister Irish Life companies, neither owns the other"),
102:("SUBSIDIARY","PayPay Bank is 75.5% owned by PayPay (record)"),
104:("DIFFERENT","Boston quant manager vs Boston architecture firm Arrowstreet"),
108:("DIFFERENT","truck maker vs independent Colombian Kenworth dealer"),
109:("SAME","yfood is the Munich meal-shake maker yfood Labs"),
110:("DIFFERENT","US cinema chain vs US boat builder"),
111:("DIFFERENT","multi-family office caprock.com vs real estate manager CapRock Partners"),
119:("SAME","FIS is the abbreviation of Fabbrica Italiana Sintetici"),
122:("SAME","Palace Resorts is the resort brand of The Palace Company, Cancún"),
127:("SUBSIDIARY","Lutronic was merged with Cynosure under Hahn & Co into Cynosure Lutronic"),
133:("PARENT","Cherokee Nation Entertainment is a subsidiary of Cherokee Nation Businesses"),
140:("SAME","SG Cricket is the brand of Sanspareils Greenlands"),
146:("SAME","same Saudi ready-mix concrete company"),
148:("PARENT","Jawa Motorcycles is one brand of Classic Legends (also Yezdi, BSA)"),
149:("DIFFERENT","Colorado obesity biotech vs Ambrosia Holdco, a BDC portfolio holding"),
150:("SAME","DCVC-backed immunotherapy company Umoja is Umoja Biopharma"),
159:("UNSURE","one third-party profile calls Jump Financial LLC a Jump Trading affiliate; not confirmed"),
160:("SAME","both the Vancouver containership lessor Seaspan"),
168:("SAME","same Stamford commodities merchant"),
169:("SUBSIDIARY","China Merchants Capital is the asset manager of China Merchants Group"),
173:("DIFFERENT","Gold Coast dealer group (NGP) vs Sydney North Shore BMW dealer"),
176:("DIFFERENT","boot maker vs nut-butter brand"),
183:("DIFFERENT","Chinese quantum computer maker vs US money-management app"),
186:("DIFFERENT","Saudi developer vs Egyptian developer"),
189:("UNSURE","miner vs exporter Gümüştaş Dış Ticaret; link to the miner not shown on its site"),
196:("DIFFERENT","sister Ping An Group subsidiaries, neither owns the other"),
200:("DIFFERENT","Danish moulded-fibre packer vs German medical-supplies group"),
203:("DIFFERENT","Utah logistics family firm vs firearms maker"),
206:("DIFFERENT","two separate Luxembourg banks"),
216:("SAME","Blip is the former Take Blip conversational AI platform, Belo Horizonte"),
221:("SAME","Kinara's website is kinaracapital.com, same Bengaluru lender"),
223:("DIFFERENT","sister Hinduja Group companies, neither owns the other"),
227:("DIFFERENT","J&F power company vs construction-tech holding"),
233:("DIFFERENT","US car dealer group vs Avolta's travel retailer Hudson"),
244:("PARENT","Kendall Electric is a division of The Kendall Group (record)"),
248:("DIFFERENT","Dutch armour maker vs US managed IT provider"),
249:("SAME","same Belgian carpet maker Associated Weavers"),
259:("DIFFERENT","Saga contractor vs Yokohama contractor"),
260:("DIFFERENT","soup maker vs wildfire reinsurer"),
263:("UNSURE","the lead Özak Holding was never tied to Özak Global Holding or another group"),
264:("DIFFERENT","sister Ping An Group subsidiaries, neither owns the other"),
265:("DIFFERENT","sister Ping An Group subsidiaries, neither owns the other"),
266:("DIFFERENT","separate Queensland state-owned energy companies"),
267:("DIFFERENT","sister Hinduja Group companies, neither owns the other"),
275:("SAME","same US veterinary group AmeriVet Partners"),
282:("DIFFERENT","Ecopetrol pipeline company vs Chilean SME accounting app"),
292:("SAME","same Kuwaiti hotel group Safir"),
294:("DIFFERENT","Catholic investment adviser vs Tennessee contractor (H.I.G.)"),
300:("PARENT","İskur Boya was founded in 2003 as an İskur group company (iskur.com)"),
310:("DIFFERENT","separate Otsuka group companies"),
316:("SUBSIDIARY","Chowking is a brand of Fresh N' Famous Foods"),
331:("SAME","same Chinese chicken-steak chain Zhengxin"),
338:("DIFFERENT","Senegalese telecom vs Malawian firm"),
342:("DIFFERENT","sister Hinduja Group companies, neither owns the other"),
345:("SAME","Africa Improved Foods Rwanda Limited is Africa Improved Foods"),
350:("DIFFERENT","Catholic health system vs Tennessee contractor (H.I.G.)"),
372:("SAME","Ardec Industries is the former groupe Ardec Métal (same Jura subsidiaries)"),
376:("DIFFERENT","airline owned by Mollah Group vs textile group"),
380:("DIFFERENT","US money app vs Chinese space-mining firm"),
394:("DIFFERENT","sister Hinduja Group companies, neither owns the other"),
396:("DIFFERENT","Paramount streaming service vs AI security start-up"),
401:("UNSURE","owner of the Zambian lender not found; Ivorian holding's activity unknown"),
407:("DIFFERENT","joinbloom.co fintech vs bloomapp.com teen investing app, different sites"),
416:("PARENT","Alios Finance Tanzania is a subsidiary of Alios Finance"),
421:("SAME","same Somali operator Golis Telecom"),
422:("SAME","Plaza's is the Venezuelan supermarket chain Automercados Plaza's"),
424:("PARENT","Advans Pakistan is a subsidiary of Advans International"),
425:("PARENT","Advans Bank Tanzania is a subsidiary of Advans International"),
426:("DIFFERENT","Singapore PE firm vs developer of the YAOKI lunar rover"),
437:("DIFFERENT","newspaper group vs bakery brand"),
438:("DIFFERENT","sister Hinduja Group companies, neither owns the other"),
439:("SAME","Seesaw is Seesaw Learning, the K-12 classroom app"),
440:("DIFFERENT","Actis digital infrastructure firm vs battery-swap firm Ample"),
}
S19={16:("PARENT","Bloody Gaming is A4Tech's gaming brand")}
def common(a,b):
    wa=set(re.findall(r'\w+',a.lower()));wb=set(re.findall(r'\w+',b.lower()))
    c=[w for w in re.findall(r'\w+',a.lower()) if w in wb]
    return c[0] if c else None
def run(inp,out,D):
    with open(out,'w') as f:
        for i,l in enumerate(open(inp)):
            p=[x.strip() for x in l.rstrip('\n').split('|')]
            a,ca,b,cb=p[1],p[2],p[4],p[5]
            if i in D: dec,why=D[i]
            else:
                c=common(a,b)
                dec="DIFFERENT"
                why=("unrelated businesses sharing only the word '%s'"%c) if c else "unrelated businesses with overlapping names"
                if ca and cb and ca!=cb: why+=" (%s vs %s)"%(ca,cb)
            f.write(json.dumps({"a":a,"b":b,"decision":dec,"why":why},ensure_ascii=False)+"\n")
run('within_18','dec_within_18.jsonl',S)
run('within_19','dec_within_19.jsonl',S19)
