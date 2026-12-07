import json
O={
("Alchemab","Alchemab Therapeutics"):("SAME","same London antibody biotech (alchemab.com)"),
("Altana AI","ALTANA"):("DIFFERENT","US supply-chain AI start-up vs German specialty-chemicals group"),
("Alianza Team®","Alianza"):("DIFFERENT","Colombian food-fats group vs US cloud communications platform"),
("Ambience","Ambience Healthcare"):("SAME","same US AI clinical-documentation company"),
("Arda Industries","Arda"):("SAME","same San Francisco AI manufacturing-software start-up"),
("Avenir Collective","Collective"):("DIFFERENT","UK Amazon-seller aggregator vs US freelancer finance platform"),
("Avenir Collective","Collective Health"):("DIFFERENT","UK Amazon-seller aggregator vs US benefits platform"),
("BIGO","BIGO Technology"):("SAME","same Singapore live-streaming company (bigo.sg)"),
("Canopy Holdings","Canopy"):("SAME","same getcanopy.com accounting practice-management software"),
("Causeway","Causeway Technologies"):("SAME","same UK construction software company (causeway.com)"),
("Collective Health","Collective"):("DIFFERENT","US benefits administrator vs US freelancer finance platform"),
("Coral Cerveja","Coral"):("DIFFERENT","Madeira beer brand vs UK bookmaker Coral"),
("Cornerstone Advisors Asset Management","Cornerstone"):("DIFFERENT","Pennsylvania wealth adviser vs UK mobile-mast company"),
("Drive REVEL","Revel"):("DIFFERENT","Spanish car subscription firm vs New York EV mobility company"),
("EET Group","EET Retail"):("DIFFERENT","Danish IT distributor vs Essar's UK fuel retail arm"),
("Esan Eczacıbaşı","Eczacıbaşı Holding"):("SUBSIDIARY","Esan is the Eczacıbaşı group's minerals company"),
("Grand Peaks","Grand Peaks Properties"):("SAME","same Denver multifamily real estate firm"),
("HistoSonics, Inc.","HistoSonics"):("SAME","same histotripsy device maker"),
("Humana Saúde","Humana"):("DIFFERENT","Brazilian health plan, not the US insurer (per research record)"),
("Luis Simoes Logistica Integrada","Grupo Simões"):("DIFFERENT","Iberian logistics firm vs Brazilian bottling group"),
("Lyte","Lyte AI"):("SAME","same US robot/vehicle perception AI start-up"),
("Magic.dev","Magic"):("SAME","same San Francisco AI coding start-up"),
("Maki Filo","Filo Corp"):("DIFFERENT","Turkish fleet lessor vs Canadian copper explorer"),
("National Resilience","Resilience"):("DIFFERENT","US biomanufacturer vs US cyber insurer"),
("Nexthop","Nexthop AI"):("SAME","same AI data-centre networking start-up (nexthop.ai)"),
("Pelago Health","Pelago"):("SAME","same virtual substance-use clinic"),
("Sequoia","Sequoia Financial Group"):("DIFFERENT","San Mateo benefits/PEO firm vs Akron wealth manager"),
("Simoldes","Grupo Simoldes"):("SAME","same Portuguese moulds and automotive parts group"),
("Siro Silk Road Temiz Enerji Depolama Teknolojileri","SIRO"):("DIFFERENT","Turkish battery maker vs Irish fibre broadband JV"),
("Sotio Biotech","Sotio"):("SAME","same PPF-backed Prague biotech; older record names Sotio Biotech as its unit"),
("Speedy Cash (CURO)","CURO Financial Technologies"):("SUBSIDIARY","Speedy Cash is a lending brand of CURO"),
("State Grid Brazil Holding","State Grid Corporation of China"):("SUBSIDIARY","Brazilian arm of State Grid Corporation of China"),
("Steward Partners","Steward Partners Global Advisory"):("SAME","same US wealth management partnership"),
("Syremis","Syremis Therapeutics"):("SAME","same Tel Aviv drug developer"),
("Tide AS","Tide"):("DIFFERENT","Norwegian transport company vs UK business-banking platform"),
("Twenty","Twenty Technologies"):("SAME","same US cyber-warfare defence start-up"),
("Weidmann Group","Weidmann Holding"):("SAME","same Swiss transformer-insulation group"),
("Whale Cloud","Whale"):("DIFFERENT","Chinese telecom software firm vs Singapore enterprise AI company"),
("Órigo Energia","Origo Energia"):("SAME","same Brazilian distributed-solar company"),
("Port","PORT 32 Marinas"):("DIFFERENT","Israeli developer-portal software vs marina operator"),
("Aboitiz Construction","Coca-Cola Europacific Aboitiz Philippines"):("DIFFERENT","construction firm vs bottler; Aboitiz affiliates, neither owns the other"),
("Avio Aero","Aero K"):("DIFFERENT","Italian aero-engine maker vs Korean airline"),
("7 Steel (7 Steel Nordic)","Nordic Capital"):("DIFFERENT","Norwegian steel mill owned by Sev.en, not Nordic Capital"),
("Ultra","Ultra Electronics"):("DIFFERENT","Brazilian fuel group (Ultra) vs UK defence electronics"),
("Kia Groupe Saint-Clair","Clair"):("DIFFERENT","French Kia dealer group vs US wage-access fintech"),
("Tiendas Mass Perú","Mass Group Holding"):("DIFFERENT","Peruvian discount stores vs Jordanian industrial holding"),
("Min Doktor","Doktor.se"):("DIFFERENT","two separate Swedish digital-health providers"),
("Vestjyllands Andel","Andel Group"):("DIFFERENT","West Jutland co-operative vs Zealand energy co-operative"),
("Haifa Port Company","Haifa Group"):("DIFFERENT","port operator vs fertiliser maker"),
("Flo Energy","FLO"):("DIFFERENT","Singapore fuel/energy firm vs EV-charging company"),
("Swiss Sense","Sense"):("DIFFERENT","Dutch bed retailer vs US home energy monitor"),
("Nielsen Car Group","Nielsen"):("DIFFERENT","Danish car dealer vs US audience measurement"),
("Scribe","Scribe Therapeutics"):("DIFFERENT","workflow software vs genome-editing biotech"),
("ICONIQ","ICONIQ Motors"):("DIFFERENT","US investment firm vs Chinese EV maker"),
("Lyte","Lyte Fiber"):("DIFFERENT","perception AI start-up vs Texas fibre ISP"),
}
out=open('dec_master_5.jsonl','w')
n=0
for l in open('pairs_new.txt',encoding='utf-8'):
  l=l.rstrip('\n')
  if not l.strip(): continue
  p=[x.strip() for x in l.split(' | ')]
  a,b,where,cty,sec=p[0],p[1],p[2],p[3],p[4]
  d,w=O.get((a,b),("DIFFERENT",f"shared word only; {cty} {sec} business is unrelated"))
  out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+'\n'); n+=1
out.close(); print(n)
import collections; print(collections.Counter(json.loads(x)['decision'] for x in open('dec_master_5.jsonl')))
miss=[k for k in O if not any(json.loads(x)['a']==k[0] and json.loads(x)['b']==k[1] for x in open('dec_master_5.jsonl'))]; print('unmatched',miss)
