import json
D={
('Arda Industries','Arda'):('SAME','both arda.ai-style San Francisco AI factory-planning software start-up'),
('Weidmann Group','Weidmann Holding'):('SAME','Weidmann Holding AG is an alias of Weidmann Group, Rapperswil'),
('Ambience','Ambience Healthcare'):('SAME','same San Francisco clinical AI company, ambiencehealthcare.com'),
('Lyte','Lyte AI'):('SAME','same Sunnyvale robot perception company, lyte.ai'),
('Lyte','Lyte Fiber'):('DIFFERENT','robot perception vs Texas fibre broadband'),
('Scribe','Scribe Therapeutics'):('DIFFERENT','workflow software vs CRISPR biotech'),
('Nexthop','Nexthop AI'):('SAME','same nexthop.ai AI networking company'),
('Sequoia Capital','Sequoia'):('DIFFERENT','VC firm vs Sequoia Consulting Group benefits/HR firm'),
('Sequoia','Sequoia Financial Group'):('DIFFERENT','San Mateo HR consulting vs Akron wealth manager'),
('Speedy Cash (CURO)','CURO Financial Technologies'):('SUBSIDIARY','Speedy Cash is a consumer-lending brand of CURO'),
('Foundry Robotics','Foundry'):('DIFFERENT','autonomous-factory start-up vs tech media company foundryco.com'),
('Magic.dev','Magic'):('SAME','same San Francisco long-context AI coding model developer'),
('Pelago Health','Pelago'):('SAME','same virtual substance-use clinic, aliases Pelago/Quit Genius'),
('Twenty','Twenty Technologies'):('SAME','same Arlington military cyber-operations start-up, twenty.io'),
('Optimera','Optimera Svenska AB'):('DIFFERENT','separate Norwegian and Swedish builders merchants; no parent link found in records'),
('Taishan Artificial Turf (Leling Taishan Artificial Turf Industry)','TaiShan Sports'):('SUBSIDIARY','turf maker owned by Taishan Sports Industry Group'),
('Causeway','Causeway Technologies'):('SAME','same UK construction software company, causeway.com'),
('National Resilience','Resilience'):('DIFFERENT','biologics CDMO vs cyber insurance company'),
('ICONIQ','ICONIQ Motors'):('DIFFERENT','US investment firm vs Shanghai EV maker'),
('Al Emadi Enterprises','Al Emadi Hospital'):('UNSURE','same family name in Doha; group pages do not show whether it owns the hospital'),
('Millet','Groupe Millet'):('DIFFERENT','Mexican glass maker vs French window maker'),
('Minor Hotels Europe & Americas','Minor Hotels'):('SUBSIDIARY','former NH Hotel Group, owned by Minor International / Minor Hotels'),
('HistoSonics, Inc.','HistoSonics'):('SAME','same histotripsy device company'),
('Steward Partners','Steward Partners Global Advisory'):('SAME','same US wealth management partnership'),
('BIGO','BIGO Technology'):('SAME','same Singapore live-streaming company'),
('Sotio Biotech','Sotio'):('SAME','same Prague PPF-backed biotech'),
('Alchemab','Alchemab Therapeutics'):('SAME','same London antibody biotech'),
('Syremis','Syremis Therapeutics'):('SAME','same Tel Aviv drug developer'),
('Grupo Azvi','Azvi'):('SAME','Seville infrastructure group and its operating company, one brand'),
('Bahwan CyberTek','Bahwan Engineering Co LLC'):('DIFFERENT','IT services (Hind Bahwan group) vs Omani engineering contractor'),
('Min Doktor','Doktor.se'):('DIFFERENT','two separate Swedish digital health providers'),
('Dole Asia Holdings','Dole Food Company'):('DIFFERENT','Itochu-owned packaged fruit business vs Dole plc fresh produce'),
('Cubic Telecom','Cubic Corporation'):('DIFFERENT','Irish connected-car connectivity (SoftBank) vs US defence/transport firm'),
('Grand Peaks','Grand Peaks Properties'):('SAME','same Denver multifamily real estate company'),
('W.R.Davies(Motors)','Davies Group'):('DIFFERENT','Welsh car dealer vs London insurance services'),
('Tide AS','Tide'):('DIFFERENT','Norwegian transport operator vs UK SME banking platform'),
('Drive REVEL','Revel'):('DIFFERENT','Spanish car subscription vs Brooklyn EV charging'),
('Drive REVEL','Revel Systems'):('DIFFERENT','Spanish car subscription vs US POS software'),
('Canopy Holdings','Canopy'):('DIFFERENT','Norwegian Investinor portfolio company vs US accounting software'),
('Nantong Construction Group','Nantong Sijian Group'):('DIFFERENT','two separate Nantong contractors'),
('EMC2','THE EMC2 GLOBAL'):('DIFFERENT','French farm co-operative vs engineering/finance firm'),
('Hydra Host','HoSt Group'):('DIFFERENT','US GPU hosting vs Dutch bioenergy technology'),
('Affinity Partners','Affinity_Global'):('DIFFERENT','Kushner PE firm vs Canadian customer management firm'),
('Swiss Sense','Sense'):('DIFFERENT','Dutch bed retailer vs US home energy monitor'),
}
out=open('dec_within_05.jsonl','a',encoding='utf-8')
n=0
for l in open('within_05',encoding='utf-8'):
    if not l.strip(): continue
    p=[x.strip() for x in l.split('|')]
    a,b=p[1],p[4]
    dec,why=D.get((a,b),('DIFFERENT',f'unrelated: {p[2]} vs {p[5]} companies sharing only a common word'))
    out.write(json.dumps({'a':a,'b':b,'decision':dec,'why':why},ensure_ascii=False)+'\n'); n+=1
print(n)
