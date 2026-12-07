import json,sys
D={
("Acceleron","Acceleron Pharma"):("DIFFERENT","fusion-energy start-up vs biotech"),
("Aquila","Aquila Air Capital"):("DIFFERENT","laser power-beaming start-up vs US aircraft financier"),
("Aquila","Aquila Clean Energy"):("DIFFERENT","Australian laser power-beaming start-up vs German renewables developer"),
("Aryaka","Aryaka Networks"):("SAME","same SASE provider; Aryaka Networks is the full name"),
("Amaze","Amaze Software"):("SAME","both the US creator commerce platform Amaze"),
("Anagram","Anagram Therapeutics"):("DIFFERENT","security software vs cystic fibrosis biotech"),
("Aura Smart","Aura Holdings"):("DIFFERENT","Bengaluru smart-home platform vs Australian property developer"),
("Bosch Energy and Building Solutions Italy","Bosch"):("DIFFERENT","former Bosch Italian unit, record says Bosch sold it c.2020-21; not the same company"),
("Canopy Immuno-Therapeutics","Canopy"):("DIFFERENT","biotech vs Utah accounting software"),
("Cape.io","Cape"):("DIFFERENT","UK ad campaign platform vs US privacy mobile carrier"),
("Coach Canada","Coach"):("DIFFERENT","Ontario bus operator vs Coach fashion brand"),
("DISA Global Solutions","DISA"):("DIFFERENT","US drug-testing firm vs Spanish DISA (disagrupo.es)"),
("Dana Safety Supply","DANA"):("DIFFERENT","US police vehicle upfitter vs Indonesian DANA (dana.id)"),
("Editions Henry Lemoine","Lemoine"):("DIFFERENT","French music publisher vs Lemoine (1lemoine.com)"),
("Electra de Autol","Electra"):("DIFFERENT","Riojan local electricity firm vs French EV charging Electra"),
("Flywheel Sports","Flywheel"):("SAME","older-sheet Flywheel is Flywheel Sports, the US indoor cycling chain"),
("Kepler Computing","Kepler"):("SAME","Kepler Computing trades as Kepler (keplercompute.com); next-gen computing, USD 245M matches its CHIPS letter"),
("Lizy Belgium","Lizy"):("SAME","same Belgian car-leasing company"),
("Mercury Studios","Mercury"):("DIFFERENT","UMG music film studio vs US business-banking fintech"),
("Novo Yaohan","Novo"):("DIFFERENT","Macau department store vs US business-banking fintech"),
("Pantheon Ventures","Pantheon"):("DIFFERENT","London private-markets investor vs San Francisco web-hosting platform"),
("Point.P","Point"):("DIFFERENT","French building merchant vs US home-equity fintech"),
("WinCommerce","VinCommerce (WinCommerce)"):("SAME","same Vietnamese WinMart operator, renamed from VinCommerce"),
("Workdry","Workdry International"):("SAME","same Chandler's Ford pump-hire group; Workdry International Ltd is its alias"),
("Grimaldi Immobiliare","Grimaldi Group S.p.A."):("DIFFERENT","Italian real-estate agency franchise vs Naples shipping group"),
("Grimaldi's Pizzeria","Grimaldi Group S.p.A."):("DIFFERENT","US pizza chain vs Italian shipping group"),
("Ample Hills","Ample"):("DIFFERENT","NY ice cream maker vs EV battery-swap firm"),
("Action Media Holdings","Action"):("DIFFERENT","US media holding vs Dutch discount retailer Action"),
("Cappelen Damm","Damm"):("DIFFERENT","Norwegian book publisher vs Spanish brewer"),
("Public Investment Corporation","Public Investment Fund"):("DIFFERENT","South African state asset manager vs Saudi sovereign fund"),
("Veritas Petroleum Services","Veritas Capital"):("DIFFERENT","Dutch marine fuel tester vs US PE firm"),
("Veritas Petroleum Services","Veritas Finance"):("DIFFERENT","Dutch marine fuel tester vs Indian lender"),
("Pomona Valley","Groupe Pomona"):("DIFFERENT","Australian company vs French food distributor; no link in record"),
("Shanghai Xingyi Cinema","Shanghai Media Group"):("DIFFERENT","cinema chain owned by Seazen/Hengdian side, not SMG"),
("Mercury Studios","Mercury Engineering"):("DIFFERENT","UK music film studio vs Irish engineering contractor"),
("Mercury Studios","Mercury Financial"):("DIFFERENT","music film studio vs US credit card lender"),
("Noble Investment Group","Noble Four Partners"):("DIFFERENT","Atlanta hospitality investor vs New York investment group"),
("Sogo Medical Group (総合メディカル)","Sogo & Seibu"):("DIFFERENT","pharmacy chain vs department stores"),
}
out=open('dec_master_24.jsonl','a')
for l in open('pairs_rest.txt'):
    p=[x.strip() for x in l.split(' | ')]
    a,b=p[0],p[1]
    dec,why=D.get((a,b),("DIFFERENT","unrelated: only a shared word; different business and/or country"))
    out.write(json.dumps({"a":a,"b":b,"decision":dec,"why":why},ensure_ascii=False)+"\n")
