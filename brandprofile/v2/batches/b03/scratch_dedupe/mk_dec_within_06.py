import json,sys
S={
('Hildene Capital Management','Hildene'):('SAME','Hildene is the short name of Stamford credit manager Hildene Capital Management'),
('ENERGO-PRO Varna','Energo-Pro'):('SUBSIDIARY','Bulgarian arm of the Czech ENERGO-PRO group (energo-pro.bg)'),
('Swarovski','Swarovski Optik'):('PARENT','Swarovski Optik, Absam, is a company of the Swarovski group; flag as group member'),
('Baker Brothers Investments','Baker Brothers Advisors'):('SAME','both are Baker Bros. Advisors LP (SEC CRD 158149)'),
('Aquarian Holdings Investment Management','Aquarian Holdings'):('SUBSIDIARY','investment management arm of Aquarian Holdings'),
('Hilltop Securities Asset Management','Hilltop Securities'):('SUBSIDIARY','asset management arm of Hilltop Securities'),
('Distributie Energie Electrica Romania','Distributie Energie Electrica Romania (DEER)'):('SAME','same Romanian distribution company; DEER is its acronym'),
('Brasif','Brasif Máquinas'):('PARENT','Brasif group distributes CASE machinery through Brasif Máquinas'),
('LATICRETE International','MYK LATICRETE India Pvt. Ltd.'):('PARENT','MYK LATICRETE is a JV of LATICRETE International and MYK Group'),
('Havila Holding AS','Havila Kystruten'):('PARENT','Havila Holding owns and consolidates Havila Kystruten'),
('Callan','Callan Family Office'):('DIFFERENT','separate partnership-owned family office, only a trademark licensee of Callan LLC'),
('Founder Group','Founder BEA Trust'):('DIFFERENT','trust is majority owned by Wuhan government; Founder held only a minority stake'),
('Master Group of Industries','Master Tiles & Ceramic Industries Ltd'):('DIFFERENT','tiles maker not among the companies on master.com.pk'),
('Iris Software','IRIS Software Group'):('DIFFERENT','US IT services (irissoftware.com) vs UK accounting software group'),
('Westcon-Comstor','Westcon Group AS'):('DIFFERENT','IT distributor vs Norwegian shipyard group (westcon.no)'),
('Octagon Credit Investors','Octagon'):('DIFFERENT','credit manager vs sports marketing agency'),
('Reliance Retail','Reliance Life Sciences'):('DIFFERENT','retail arm of Reliance Industries vs separate promoter-owned biotech'),
('Reliance General Insurance','Reliance Life Sciences'):('DIFFERENT','insurer of the former Anil Ambani group vs biotech'),
('Fujian Motor Industry Group','Fujian Jinuo'):('DIFFERENT','state carmaker vs CVC-backed roadside assistance firm'),
('China Datang','Datang Telecom Group'):('DIFFERENT','power generator vs telecom equipment group'),
('Guangxi Investment Group','Guangxi Automobile Group'):('DIFFERENT','provincial investment group vs Liuzhou carmaker'),
('Berkshire Property Advisors','Berkshire Partners'):('DIFFERENT','real estate manager vs Boston private equity firm'),
('Feser-Graf','GRAF'):('DIFFERENT','car dealer group vs Teningen rainwater tank maker'),
}
out=[]
for ln in open('within_06',encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    p=[x.strip() for x in ln.split('|')]
    a,b=p[1],p[4]
    d=S.get((a,b)) or ('DIFFERENT','names share only a common word; different countries or sectors')
    out.append({"a":a,"b":b,"decision":d[0],"why":d[1]})
with open('dec_within_06.jsonl','w',encoding='utf-8') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
from collections import Counter
print(len(out),Counter(o['decision'] for o in out))
