import json
B='/home/user/rg42/brandprofile/v2/batches/b03/scratch_dedupe/'
O={
('Freudenberg Medical','Freudenberg & Co. KG'):('SUBSIDIARY','medical CDMO of the Freudenberg Group, ultimate parent Freudenberg & Co. KG'),
('Freudenberg Medical','Freudenberg Home and Cleaning Solutions (Vileda)'):('DIFFERENT','sister business groups of Freudenberg; neither owns the other'),
('Freudenberg Medical','Freudenberg Sealing Technologies'):('DIFFERENT','sister business groups of Freudenberg; neither owns the other'),
('Frey New Energy','Emil Frey Holding AG'):('DIFFERENT','LFP battery maker vs Swiss car dealer group; no link in record'),
('Foodmart (Spar Georgia)','SPAR International'):('DIFFERENT','Georgian SPAR franchise licensee, not owned by SPAR International'),
('Globus Family of Brands','Globus Holding GmbH & Co. KG'):('DIFFERENT','Swiss-rooted tour operator vs German hypermarket group'),
('Globus Travel Services','Globus Holding GmbH & Co. KG'):('DIFFERENT','Swiss tour operator vs German hypermarket group'),
('Glow Recipe','Glow'):('DIFFERENT','US skincare brand vs AI endpoint-security company'),
('Ginger Hotels','Ginger'):('DIFFERENT','Indian IHCL hotel brand vs US mental-health app'),
('Ginger Hotels','Ginger Group'):('DIFFERENT','Indian IHCL hotel brand vs French engineering group'),
('Guaranteed Rate Affinity','Rate'):('SUBSIDIARY','joint venture of Rate (Guaranteed Rate) and Anywhere Real Estate'),
('Guild Mortgage','Guild Group Holdings'):('DIFFERENT','US mortgage lender vs Australian insurer'),
('HAHN+KOLB','Hahn Gruppe'):('DIFFERENT','tools distributor vs Stuttgart car dealer group'),
('HFW','The HFW Cos.'):('DIFFERENT','London law firm vs US engineering firm'),
('Heirloom Carbon Technologies','Heirloom'):('SAME','same US limestone direct-air-capture company'),
('Imperial','Imperial Dade'):('DIFFERENT','Imperial Supplies (maintenance supplies) vs foodservice packaging distributor'),
('Imperial','Imperial Logistics'):('DIFFERENT','US maintenance supplies vs South African logistics group'),
('Jupiter','Jupiter Power'):('DIFFERENT','Indian neobank vs US battery storage developer'),
('Jupiter Intelligence','Jupiter'):('DIFFERENT','US climate-risk software vs Indian neobank Jupiter Money'),
('KOVI TECNOLOGIA','Kovi'):('SAME','same Brazilian car rental for app drivers (kovi.com.br)'),
('Keter Publishing','Keter Group'):('DIFFERENT','Israeli book publisher vs plastics maker Keter'),
('Khalifa A. Algosaibi Investment','Khalifa Algosaibi Investment Co.'):('SAME','same Saudi Algosaibi family investment group'),
('Lead Chemical','LEAD'):('DIFFERENT','Japanese patch pharma maker vs Indian school edtech'),
('Lotte Property & Development','Lotte Hotel'):('DIFFERENT','sister affiliates in Lotte Group; neither owns the other per record'),
('MCR Hotels','MCR Property Group'):('DIFFERENT','US hotel owner vs Manchester UK property developer'),
('Madison Industries','Madison Air'):('PARENT','Madison Air is owned/controlled by Madison Industries'),
('Mainland Civil','Mainland Group'):('DIFFERENT','Australian civil contractor vs NZ dairy business'),
('Mansour Rabia Medical Group','Mansour Group'):('DIFFERENT','Jadwa-owned Saudi pharma wholesaler vs Egyptian Mansour Group'),
('Miyagi Daihatsu','Daihatsu'):('UNSURE','separate dealer company, not Daihatsu itself; whether Daihatsu owns it not found'),
('Monumental','Monumental Sports & Entertainment'):('DIFFERENT','robotic stone-carving start-up vs DC sports company'),
('Navitas Solar','Navitas'):('DIFFERENT','Indian solar module maker vs Australian education group'),
('Netz Toyota Toyama','Toyota Industries'):('DIFFERENT','Toyota car dealer vs forklift maker Toyota Industries'),
('Saga Toyota','Toyota Industries'):('DIFFERENT','Toyota car dealer vs forklift maker Toyota Industries'),
('Open Access Data Centres','Access Industries'):('DIFFERENT','WIOCC group data centres vs Blavatnik holding'),
('Orkuveita Reykjavíkur (Reykjavik Energy)','Orkuveita Reykjavikur'):('SAME','same Reykjavik utility, accent only'),
('Papaya','Papaya Global'):('DIFFERENT','LA bill-payment app vs Israeli payroll fintech'),
('Penta Real Estate','Penta Investments'):('SUBSIDIARY','developer owned by Penta Investments per record'),
('Plum Goodness','Plum'):('DIFFERENT','Indian vegan skincare vs Chinese secondhand e-commerce'),
('Port Authority of Thailand','Port'):('DIFFERENT','Thai state port operator vs US developer-portal software'),
('Quintain','Quintain Estates & Development'):('SAME','same Wembley Park developer, short name'),
('Riddell Sports Group','Riddell'):('SAME','same US football helmet maker'),
('Riva Acciaio','Gruppo Riva'):('SUBSIDIARY','Italian arm of the Riva steel group'),
('Sabena Engineering','Sabena technics'):('DIFFERENT','Belgian Orizio-group MRO vs French Sabena technics'),
('Sana Malawi','Sana'):('DIFFERENT','Malawian supermarkets vs Swedish enterprise AI company on master'),
('Securitas India','Securitas AG (Switzerland)'):('DIFFERENT','Indian guarding firm vs Swiss Securitas AG'),
('Signal','Signal AI'):('DIFFERENT','Chicago Signal group vs London media-intelligence AI'),
('Signal','Signal Iduna'):('DIFFERENT','Chicago Signal group vs German insurer'),
('Sinochem Holdings','Sinochem Energy'):('PARENT','Sinochem Energy is a unit of the Sinochem group'),
('SJ Higgins Group','Higgins Group'):('DIFFERENT','Australian builder vs UK residential contractor'),
('Suntory Beverage & Food GB&I (Lucozade Ribena Suntory)','Suntory Holdings'):('SUBSIDIARY','UK arm ultimately owned by Suntory Holdings'),
('Thompson Pump','Thompson Holdings'):('DIFFERENT','Florida pump maker vs Alabama engineering group'),
('United Launch Alliance (ULA)','United Launch Alliance'):('SAME','same Boeing-Lockheed launch joint venture'),
('Wheel Pros','Wheel'):('DIFFERENT','aftermarket wheels vs telehealth platform'),
('b.well Connected Health','Well'):('DIFFERENT','consumer health-data platform vs Well Health communications'),
('Tower Transit','American Tower Corporation Europe'):('DIFFERENT','Kelsian-owned bus operator vs tower company'),
('fischer group','Fischer Connectors'):('DIFFERENT','German fixings maker vs Swiss connector maker'),
('fischer group','Fischer Sports'):('DIFFERENT','German fixings maker vs Austrian ski maker'),
('Grupo Puma','Puma'):('DIFFERENT','Spanish building chemicals vs sportswear brand'),
('Grupo Puma','Puma Energy'):('DIFFERENT','Spanish building chemicals vs fuel distributor'),
('Fox Motors','Fox Racing'):('DIFFERENT','Michigan car dealer vs motocross apparel'),
('MacLean Power Systems','MacLean Engineering'):('DIFFERENT','US grid hardware vs Canadian mining vehicles'),
('Wave Financial','Wave Mobile Money'):('DIFFERENT','Canadian SME accounting (H&R Block) vs African mobile money'),
}
out=open(B+'dec_master_17.jsonl','w')
n=0
for l in open(B+'pairs_new_b.txt'):
    if not l.strip(): continue
    p=[x.strip() for x in l.split('|')]
    a,b=p[0],p[1]
    d,w=O.get((a,b),('DIFFERENT',f'unrelated companies sharing only a word ({p[3] or "country n/a"} {p[4]} vs other business)'))
    out.write(json.dumps({'a':a,'b':b,'decision':d,'why':w},ensure_ascii=False)+'\n'); n+=1
out.close()
used=set(O)
pairs=set(tuple(x.strip() for x in l.split('|')[:2]) for l in open(B+'pairs_new_b.txt') if l.strip())
print(n, 'unused overrides', used-pairs)
