import json
D='/home/user/rg42/brandprofile/v2/batches/b03/scratch_dedupe/'
lines=[l.rstrip('\n') for l in open(D+'pairs_new.txt') if l.strip()]
S={
5:("SAME","same Berlin budget hotel and hostel chain (A&O)"),
67:("SAME","same US K-12 curriculum company (amplify.com)"),
98:("SAME","same Salvadoran bank owned by Bancolombia/Grupo Cibest"),
143:("SAME","same Charlotte NC fibre network company"),
168:("SAME","FirstLight is FirstLight Fiber, New Hampshire fibre provider"),
182:("SAME","same company, name order reversed"),
210:("SAME","Kredivo is the app/brand of Kredivo Group"),
217:("SAME","Lumos is Lumos Fiber (lumosfiber.com)"),
220:("SAME","same Hangzhou AI nanodelivery biotech"),
270:("SAME","Second Front is Second Front Systems (Game Warden)"),
69:("SAME","same Andersen brand: Andersen Global is the worldwide association founded and led by the US firm Andersen (formerly Andersen Tax)"),
126:("SUBSIDIARY","CapitaLand Development is the development arm of CapitaLand Group"),
136:("SUBSIDIARY","Cima is a Coesia group company"),
81:("SUBSIDIARY","Arden University owned by Global University Systems since 2016"),
211:("SUBSIDIARY","Lefebvre Dalloz is the French national brand of Lefebvre Group"),
279:("SUBSIDIARY","Swire Hotels is ultimately owned by John Swire & Sons"),
281:("SUBSIDIARY","Swire Hotels is the hotel arm of Swire Properties"),
255:("UNSURE","may be a Pilot Company unit, but neither company's site confirms it"),
}
WHY={
6:"different hotel brand",
21:"UAE fintech vs Nebraska fibre provider",
40:"sister Adani Enterprises units, separate companies",
42:"sister Adani Enterprises units, separate companies",
43:"sister Adani Group units, separate companies",
4:"US sports replay tech vs Italian denim brand",
49:"Paraguayan retailer vs US grocery distributor",
53:"US integration software vs identity/fraud platform",
68:"door/window maker unrelated to tax network",
74:"Lancashire textiles firm vs Andrew telecom antennas",
76:"Anhembi Morumbi belongs to Anima, not GUS",
85:"airline vs Aruba telecom/IT company",
86:"nylon maker vs San Francisco insurtech",
92:"UK housebuilder vs US online lender",
138:"sister companies in the Fidelity-owned Colt group; separate businesses",
147:"freight forwarder vs insurance claims services",
169:"Thai parcel carrier vs Brazilian benefits / US parking firm",
171:"engineering software vs Miami real estate firm",
178:"UK sanctions-screening fintech vs Hyderabad IT services",
191:"HD Hyundai/Lotte refinery JV vs Hyundai Motor group finance arm",
196:"sister Hitachi subsidiaries, separate businesses",
199:"HD Hyundai/Lotte refinery JV vs Hyundai Motor group finance arm",
224:"sister Macquarie Group units (lessor vs bank)",
239:"US medical devices vs Korean game company",
263:"RELX exhibitions business vs Reed recruitment",
272:"Spanish HR software vs US AI voice start-up",
277:"title insurance tech vs solar finance company",
280:"sister Swire group business (bottler), not owner",
290:"spun out of Trendyol, now 85% owned by Uber; shares the name only",
292:"NEQSOL-owned brand licensee vs Vodafone Germany",
}
out=open(D+'dec_master_14.jsonl','w')
for i,l in enumerate(lines,1):
    p=[x.strip() for x in l.split('|')]
    a,b=p[0],p[1]
    if i in S: d,w=S[i]
    else: d,w="DIFFERENT",WHY.get(i,"unrelated companies sharing a common word (%s / %s)"%(p[3] or "country n/a",p[4]))
    out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+"\n")
out.close()
print(len(lines))
