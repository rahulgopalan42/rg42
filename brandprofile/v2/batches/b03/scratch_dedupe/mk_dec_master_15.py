import json
D='/home/user/rg42/brandprofile/v2/batches/b03/scratch_dedupe/'
lines=[l.rstrip('\n') for l in open(D+'pairs_new.txt') if l.strip()]
S={
24:("SAME","same Guangzhou/Westlake Village bone-disease biotech (Angitia)"),
26:("SAME","Ankura is Ankura Consulting Group, US advisory firm"),
86:("SAME","Bottle Star is the renamed Jiangxiaobai drinks group"),
87:("SAME","Boulevard Labs is the Boulevard salon/spa software company (record alias Boulevard)"),
106:("SAME","same Scottsdale vacation rental company Casago"),
116:("SAME","Chaitin is Beijing cybersecurity firm Chaitin Tech"),
127:("SAME","Cineworld is Cineworld Group"),
174:("SAME","Futureal is Futureal Group, Budapest developer"),
179:("SAME","Glas is Global Loan Agency Services (GLAS)"),
182:("SAME","Grup Mediapro is Barcelona media group Mediapro"),
193:("SAME","JW Aluminum is JW Aluminum Holding (jwaluminum.com)"),
198:("SAME","Luckia Gaming Group is Grupo Luckia (alias Luckia)"),
107:("PARENT","Casago acquired Vacasa; Vacasa now 'a Casago company'"),
128:("PARENT","Cineworld Parent is the Regal US parent inside Cineworld Group"),
61:("SUBSIDIARY","Bayport Financial Services SA is part of Mauritius holding Bayport Management"),
124:("SUBSIDIARY","China Railway 14th Bureau is a CRCC subsidiary"),
192:("SUBSIDIARY","Indorama Eleme is a unit of Indorama Corporation"),
194:("SUBSIDIARY","Koch Fertilizer is a Koch Industries business"),
195:("SUBSIDIARY","Koch Fertilizer is a business of Koch, Inc."),
}
WHY={
5:"sister Haier units (Japan appliances vs Chinese clean energy), separate companies",
54:"Bajaj Auto captive lender vs Bajaj Finserv insurer, separate group companies",
60:"sister Bayport subsidiaries in South Africa and Colombia",
100:"separate independent Blue Cross licensees",102:"separate independent Blue Cross licensees",103:"separate independent Blue Cross licensees",
145:"UAE DBA Group vs Qatar's Darwish Holding, different groups",
155:"US physician group vs Envision energy group",
158:"Indian Exide Industries unit vs unrelated Exide Technologies",
197:"Neuwied tape maker Lohmann is separate from Lohmann & Rauscher",
227:"sister Reliance Industries units, separate companies",
238:"NorgesGruppen-owned SPAR licensee, not owned by SPAR International",
69:"Australian Toyota dealer vs Toyota Industries",
245:"Israeli Toyota importer vs Toyota Industries",
23:"Brazilian wealthtech start-up vs Ypê cleaning products maker",
1:"UK construction firm vs Paris software start-up",
2:"UK construction firm vs US health benefits firm",
4:"Chinese home furnishings vs Israeli cyber/Canadian real estate Dream",
16:"publisher/producer vs identity fraud platform",
17:"media company vs biotech",18:"NZ yacht builder vs identity fraud platform",
30:"Greek ship manager vs US energy data platform",
38:"UK media vs US insurtech",
51:"fresh produce firm vs UK fintech",
97:"US mortgage lender vs accounting software",
98:"property analytics vs mobile carrier",
129:"generic drug non-profit vs UK public-sector software",
139:"US mortgage lender vs UK mobile mast company",
143:"lighting maker vs New York fintech",
202:"water meter maker vs Korean game company",
218:"Belgian port authority vs developer portal software",
229:"Korean SK Group unit vs unrelated Planet",
14:"Turkish health company vs US fintech",
94:"Vietnamese IT services vs Miami developer",
138:"Kenyan e-commerce vs US energy firm",
}
out=open(D+'dec_master_15.jsonl','w')
for i,l in enumerate(lines,1):
    p=[x.strip() for x in l.split('|')]
    if i in S: d,w=S[i]
    else: d,w="DIFFERENT",WHY.get(i,"unrelated companies sharing a word in the name")
    out.write(json.dumps({"a":p[0],"b":p[1],"decision":d,"why":w},ensure_ascii=False)+'\n')
out.close()
from collections import Counter
print(len(lines),Counter(json.loads(x)['decision'] for x in open(D+'dec_master_15.jsonl')))
