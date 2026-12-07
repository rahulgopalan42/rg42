import json,sys
special={
("Darwish Interserve Facility Management","Darwish Holding"):("UNSURE","DIFM is fully owned by Al Darwish United (its site); Darwish Holding's site does not name ADU or DIFM, so the group link is not shown"),
("Hayat Finans","Hayat Holding"):("SUBSIDIARY","participation bank founded and owned by Hayat Holding (research record)"),
("Khalifa A. Algosaibi Investment CJSC","Khalifa Algosaibi Investment Co."):("SAME","same Saudi investment company; legal form suffix differs"),
("NEOENERGIA S.A","Neoenergia"):("SAME","same Brazilian utility, legal suffix only"),
("Wipro PARI","Wipro Enterprises"):("SUBSIDIARY","owned via Wipro Infrastructure Engineering by Wipro Enterprises (research record)"),
("Xcite by Alghanim Electronics","Alghanim Industries"):("SUBSIDIARY","Xcite electronics retail chain of Alghanim Industries, Kuwait"),
("Zamil Offshore Services Company","Zamil Group Holding Company"):("SUBSIDIARY","parent is Zamil Group Holding Company (research record)"),
("Tata Hitachi","Hitachi Energy"):("DIFFERENT","construction-machinery JV vs Hitachi's power-grid business; different companies"),
("Riva Industries","Gruppo Riva"):("DIFFERENT","Moroccan steelmaker of Meski Invest vs Italian Riva steel group"),
("Axio AS","axio"):("DIFFERENT","Norwegian head-office company vs Indian consumer-finance NBFC (ex-Capital Float)"),
("Basa","BASA Saneamento Ambiental"):("DIFFERENT","Paraguayan bank (bancobasa.com.py) vs Brazilian sanitation firm"),
("SANA Hotels","Sana"):("DIFFERENT","Portuguese hotel chain vs Swedish enterprise AI company"),
("SDC Capital Partners","SDC"):("DIFFERENT","New York digital-infrastructure investor vs UK building contractor"),
("Nakheel Landscapes","Nakheel"):("DIFFERENT","Qatari landscaping contractor vs Dubai property developer"),
("Supermercados Bravo","Bravo"):("DIFFERENT","Dominican supermarket chain vs generic short name; no link shown"),
("Orchard","Orchard Street Investment Management"):("DIFFERENT","US home brokerage (ex-Perch) vs UK property fund manager"),
("Hyundai Welding","Hyundai Capital"):("DIFFERENT","welding consumables maker vs Hyundai Motor's finance arm"),
("Royale Hayat Hospital","Hayat Holding"):("DIFFERENT","Kuwaiti hospital vs Turkish holding"),
("Rockpoint","Rockpoint Gas Storage"):("DIFFERENT","US real-estate investment manager vs Canadian gas storage"),
("Loop Capital","Loop"):("DIFFERENT","US investment bank/asset manager vs unrelated short name"),
("Energo Group","Energo-Pro"):("DIFFERENT","Indian plant engineering firm vs Czech hydropower group"),
("Assent Steel Industries","Assent"):("DIFFERENT","Dubai steel fabricator vs unrelated Assent"),
("Starwood Orman Ürünleri","Starwood Capital Group"):("DIFFERENT","Turkish wood-panel maker vs US investment firm"),
("Olympus Partners","OM Digital Solutions Corporation (OM System / ex-Olympus cameras)"):("DIFFERENT","US private equity firm vs Japanese camera maker"),
}
out=open("dec_master_7.jsonl","a")
c={}
for line in open("pairs_new.txt",encoding="utf-8"):
    if not line.strip(): continue
    f=[x.strip() for x in line.split("|")]
    a,b=f[0],f[1]
    d,w=special.get((a,b),("DIFFERENT",f"unrelated companies sharing a word ({f[3] or 'n/a'}, {f[4]})"))
    out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+"\n"); out.flush()
    c[d]=c.get(d,0)+1
print(c, sum(c.values()))
missing=[k for k in special if k not in {(l.split('|')[0].strip(),l.split('|')[1].strip()) for l in open('pairs_new.txt',encoding='utf-8')}]
print("unused",missing)
