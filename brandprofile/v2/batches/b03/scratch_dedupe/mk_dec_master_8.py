import json
L=[l.rstrip('\n').split(' | ') for l in open('pairs_new.txt',encoding='utf-8') if l.strip()]
S={1:"1919.cn is the 1919 Wines & Spirits liquor e-commerce platform of Chengdu",
19:"same Indian microfinance lender, legal suffix only",
26:None,
44:"Cerdia is Cerdia International (Basel acetate tow, ex-Rhodia/Solvay Acetow)",
97:"same Los Angeles lawsuit-funding company, legal suffix only",
113:"record's website is humaninterest.com; the advisor entity of the same 401(k) provider",
118:"Irmãos Muffato is the legal entity behind the Grupo Muffato supermarkets",
121:"Jumei International Holding is the Jumei beauty e-commerce company",
131:"McNeill Hotel Company is the same Germantown, Tennessee hotel operator",
161:"probiocdmo.com is GenScript ProBio, the same CDMO",
162:"same Indian NBFC, legal suffix only",
205:"Vistaar Financial Services is the legal name of Vistaar Finance",
209:"same Texas rocket-motor company, shortened name"}
P={26:"Axonic Insurance's site says it is 'rooted in the backing of Axonic Capital'"}
SUB={18:"A&M Capital is the private-equity affiliate of Alvarez & Marsal (record: 'strategically associated'), not the same firm"}
W={13:"Bosnian group vs Italian car maker",15:"Algerian postal service vs national airline",16:"French car-dealer group vs US simulation software firm",
23:"Brasília cash-and-carry chain Dia a Dia vs Carrefour's Atacadão; different companies",58:"Brazilian regional wholesaler vs Carrefour's Atacadão",
31:"Singapore e-scooter operator vs US employee-benefits firm Beam",35:"Sandefjord car workshop/dealer; overlap is only the word 'bil' (car)",
39:"fintech lender vs US construction group",40:"fintech lender vs mobile deep-linking software firm",
47:"US dairy vs South African Clover Industries",48:"Californian dairy vs South African Clover Industries",
60:"Japanese pachinko operator vs Spanish energy retailer",62:"US investment adviser vs auto-parts maker Dana",
71:"Swedish snack maker vs US Spanish-language broadcaster",79:"PE firm Freeman Spogli vs events company Freeman",
80:"G Squared venture firm vs I Squared infrastructure fund",83:"Turkish Gama Holding power arm vs Egyptian Gama Construction (gama.com.eg)",
84:"hedge fund vs drinks distributor",95:"Hedin Construction (Hedin Group) is at most a sister of the car business, neither owns the other",
96:"Swedish builder vs Swedish car dealer; at most sister companies",
98:"sister Hitachi units, neither owns the other",99:"Hitachi/GE Vernova nuclear JV vs Hitachi's grid business; not the same company",
116:"Colombian Yamaha motorcycle maker/distributor vs Yamaha's US finance arm",117:"US real-estate credit manager vs Dubai commodities trader",
122:"Danish utility vs JYSK home-furnishing retailer",123:"Norwegian grocery chain vs Czech travel site",
124:"Korean auto-parts JV of Valeo SA vs Irish food group Valeo Foods",143:"Alaska Native corporation vs Saudi grocery delivery app",
147:"robotic bronchoscopy maker vs unrelated fintech/education companies named Noah",148:"US healthcare staffing vs Brazilian fintech Nomad",
149:"Brazilian wholesaler vs US fintech Novo",150:"deployment software vs Octopus energy",151:"deployment software vs Octopus Energy",
153:"Norwegian project-control software vs Omega watches",159:"US travel booking platform vs German fashion retailer",
160:"agricultural microbes vs solar developer",169:"Fukushima company vs Finnish landlord SATO",170:"US investment manager vs software firm Sentry",
171:"investment manager vs Sentry Insurance",178:"Australian business lender vs French insurance-AI firm",
189:"music streaming service vs US biomaterials firm",204:"Serbian healthcare company vs AI firm Vega",
213:"Chinese silk group vs US storage-software firm Silk",214:"Chinese copper materials maker vs marketing firm Material",
216:"Chinese department store vs US food-plant designer"}
out=open('dec_master_8.jsonl','a',encoding='utf-8')
for i,p in enumerate(L,1):
  a,b=p[0],p[1]
  if i in S and S[i]: d,w='SAME',S[i]
  elif i in P: d,w='PARENT',P[i]
  elif i in SUB: d,w='SUBSIDIARY',SUB[i]
  else: d,w='DIFFERENT',W.get(i,"shared generic word only; different business and/or country")
  out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+'\n')
out.close()
