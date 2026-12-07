import json,sys
D='/home/user/rg42/brandprofile/v2/batches/b03/scratch_dedupe/'
special={
('Blip (formerly Take)','Blip'):('SAME','both blip.ai, Brazilian conversational AI (Take Blip)'),
('BIGO (Bigo Live)','BIGO Technology'):('SAME','Singapore Bigo Live operator owned by JOYY; same company'),
('Castleton Commodities','Castleton Commodities International'):('SAME','same Stamford energy merchant (CCI)'),
('Citgo','CITGO Petroleum Corporation'):('SAME','same US refiner CITGO'),
('FIS (Fabbrica Italiana Sintetici)','Fabbrica Italiana Sintetici'):('SAME','same Italian API maker FIS'),
('GTA','GTA Teleguam'):('SAME','Guam telecom operator GTA is GTA Teleguam'),
('HBF Health','HBF'):('SAME','HBF (hbf.com.au), Australian health insurer, already on master as HBF'),
('Docomo Pacific','NTT Docomo'):('SUBSIDIARY','Guam operator Docomo Pacific is owned by NTT Docomo'),
('China Merchants Capital','China Merchants Group'):('SUBSIDIARY','record names China Merchants Group as shareholder/ultimate owner'),
('China Merchants Capital','Merchants Bank'):('DIFFERENT','existing is Merchants Bank of Carmel, Indiana'),
('Godrej Infotech','Godrej Capital'):('DIFFERENT','sister Godrej group companies, neither owns the other'),
('Akita Toyota','Toyota Industries'):('DIFFERENT','Japanese Toyota dealer, not part of Toyota Industries'),
('Cengiz Makina','Cengiz Holding'):('DIFFERENT','Istanbul machining firm of the IMPRO group, not Cengiz Holding'),
('Entek Elektrik','ENTEK'):('DIFFERENT','Turkish Koc power producer vs US battery separator maker'),
('Crux OCM','Crux'):('DIFFERENT','Canadian control-room software vs New York tax-credit platform'),
('Crystal Flash','Flash'):('DIFFERENT','US fuel distributor vs Brazilian benefits fintech'),
('Bold Commerce','Bold'):('DIFFERENT','Canadian checkout software vs Colombian SME fintech'),
('Brimstone Games','Brimstone'):('DIFFERENT','Swedish game studio vs US cement maker'),
('Boulevard Theatres','Boulevard'):('DIFFERENT','cinema operator vs salon software firm'),
('Bravo! Italian Kitchen','Bravo'):('DIFFERENT','US restaurant chain vs Mexican debt-relief firm'),
('Antares Diffusion','Antares'):('DIFFERENT','French distributor vs US nuclear microreactor maker'),
('Covenant Capital Group','Covenant'):('DIFFERENT','real estate manager vs Houston defence technology firm'),
('Ample Parks','Ample'):('DIFFERENT','digital infrastructure company vs US battery-swapping firm'),
('Athena Infinite Spirit Ltd','Athena'):('DIFFERENT','UK Surrey company vs Australian home lender'),
('Avant Consult','Avant'):('DIFFERENT','UK consultancy vs Chicago online lender'),
('Helix Health','Helix'):('DIFFERENT','Icelandic health software vs US genomics firm'),
('Dana Petroleum','DANA'):('DIFFERENT','UK KNOC oil subsidiary vs Indonesian e-wallet'),
('CSI','CSI Construction Co.'):('DIFFERENT','US bank-software firm (csiweb.com) vs Colorado contractor'),
('Bloom (bloomapp.com)','Bloom'):('DIFFERENT','US investing app vs London banking-as-a-service fintech'),
('Dynamo','Dynamo Capital'):('DIFFERENT','Francisco Partners software holding vs an investment firm'),
('Hudson','Hudson River Trading'):('DIFFERENT','Avolta airport retailer vs trading firm'),
('Fairstone Group','Fairstone Bank of Canada'):('DIFFERENT','UK advice group vs Canadian bank'),
('EKO','Eko Health'):('DIFFERENT','Greek fuel retailer vs US health device firm'),
('Even Telecom','Groupe Even'):('DIFFERENT','Mexican telecom vs French dairy group'),
('Fenway Partners','Fenway Sports Group'):('DIFFERENT','PE firm vs sports owner, unrelated'),
}
out=open(D+'dec_master_18.jsonl','a')
n=0
for l in open(D+'pairs_new_a.txt'):
    if not l.strip(): continue
    p=[x.strip() for x in l.split('|')]
    a,b=p[0],p[1]
    dec,why=special.get((a,b),('DIFFERENT','only a shared common word; different names, sectors or countries'))
    out.write(json.dumps({'a':a,'b':b,'decision':dec,'why':why},ensure_ascii=False)+'\n'); n+=1
print(n)
