import json,sys
special={
("Aspen Medical Products","Aspen Medical"):("DIFFERENT","US medical products maker vs Australian healthcare services firm"),
("Barnes Aerospace","Barnes Group"):("SUBSIDIARY","aerospace business of Barnes Group"),
("Bibby Line Group","Bibby Financial Services"):("PARENT","Bibby Line Group operates Bibby Financial Services"),
("Biolab","Biolab Sanus"):("DIFFERENT","French healthcare business vs Brazilian pharma company"),
("Brussels Worldwide Services","Brussels Airlines"):("UNSURE","Zaventem services firm, not the airline; ownership not found (trendstop 403)"),
("Emergent Cold LatAm","Emergent"):("DIFFERENT","LatAm cold storage vs Indian software company"),
("Emergent Cold LatAm","Emergent Cold"):("UNSURE","same brand and cold-storage business; current link not stated on its site"),
("Fubon Hyundai Life Insurance","Fubon Life"):("SUBSIDIARY","Korean life insurer controlled by the Fubon group"),
("Fubon Hyundai Life Insurance","Hyundai Capital"):("DIFFERENT","Hyundai Capital is a separate financier, not its owner"),
("Geely Riddara","Geely Holding Group"):("SUBSIDIARY","Riddara is a Geely vehicle brand"),
("Gentiva Health Services","Gentiva"):("SAME","Gentiva is the short name of Gentiva Health Services"),
("Hearst Television","The Hearst Corporation"):("SUBSIDIARY","TV station group of Hearst"),
("Harbert Management Corporation","BL Harbert International"):("DIFFERENT","investment firm vs separate construction contractor"),
("Geiger Transilvania","Geiger"):("DIFFERENT","Romanian builder vs US promotional products distributor"),
("Dennis Eagle","Dennis Group"):("DIFFERENT","UK refuse truck maker vs US food plant engineer"),
("Avant Tecno","Avant"):("DIFFERENT","Finnish loader maker vs US online lender"),
("Greenlight Capital","Greenlight"):("DIFFERENT","hedge fund vs kids fintech"),
("Athena Renewable Energy","Athena"):("DIFFERENT","renewables platform vs executive assistant service"),
("Elmet International","The Elmet Group"):("DIFFERENT","Romanian defence manufacturer vs US tungsten products maker"),
("EFFY","Effy Jewelry"):("DIFFERENT","Portuguese SaaS vs US jeweller"),
("Diana Com","Diana Holding"):("DIFFERENT","Romanian retailer vs unrelated holding group"),
("Alma Health","Alma"):("DIFFERENT","UAE health start-up vs payments company"),
("Collective Minds","Collective"):("DIFFERENT","Swedish radiology platform vs unrelated firm"),
("Canopy Care","Canopy"):("DIFFERENT","US care start-up vs Brazilian software holding"),
("Crisp & Green","Crisp"):("DIFFERENT","US restaurant chain vs Dutch grocery app"),
("Camino","Camino Financial"):("DIFFERENT","Kaszek education start-up vs US lender"),
("Arrow 2025","Arrow Global"):("DIFFERENT","AP software borrower vs UK investment manager"),
("GSA Capital Partners","GSA"):("DIFFERENT","quant hedge fund vs other GSA firms"),
("Fortune Care","FPG (Fortune Prime Global)"):("DIFFERENT","Chinese healthcare vs online forex broker"),
("Fortune Care","Fortune Prime Global (FPG)"):("DIFFERENT","Chinese healthcare vs online forex broker"),
}
out=open('dec_master_20.jsonl','a')
n=0
for line in open('pairs_new_a.txt'):
    p=[x.strip() for x in line.rstrip('\n').split('|')]
    if len(p)<2: continue
    a,b=p[0],p[1]
    d,w=special.get((a,b),("DIFFERENT","only a shared word; different business, country or sector"))
    out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+"\n"); n+=1
print(n)
