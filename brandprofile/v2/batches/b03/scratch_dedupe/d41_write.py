import json
O={
("Ark","Ark Data Centres"):("UNSURE","Ark is an unnamed-site LocalGlobe portfolio entry; portfolio page could not be read to compare with the UK data-centre operator"),
("Ark","Ark Energy"):("DIFFERENT","LocalGlobe venture portfolio entry vs Korea Zinc's Australian renewables developer"),
("Conterra Ultra Broadband","Conterra Broadband Services"):("SAME","both are the conterra.com US fibre network operator (earlier decision: Conterra = Conterra Broadband Services)"),
("CrossBoundary Energy","CrossBoundary"):("SAME","master CrossBoundary row is the Kenyan group described by its clean-energy platform CrossBoundary Energy: same brand"),
("Fridays","TGI Fridays"):("DIFFERENT","fridays.co.uk is a Kent egg and food producer, not the restaurant chain"),
("Acquire.com","Acquire"):("DIFFERENT","US start-up marketplace vs Japanese game developer owned by Kadokawa"),
("Capsule Japan","Capsule"):("DIFFERENT","Japanese DBJ Capital portfolio company vs New York digital pharmacy"),
("FirstLight Home Care","FirstLight"):("DIFFERENT","home-care franchise vs FirstLight Fiber network provider"),
("West Shore Home","West Shore"):("DIFFERENT","home remodeller vs Boston real-estate investor"),
("Swell","Swell Energy"):("DIFFERENT","S'well drinkware brand vs California solar-plus-battery company"),
("CORA Physical Therapy","Cora"):("DIFFERENT","US physical therapy vs Brazilian SME fintech"),
("USM Modular Furniture","Modular"):("DIFFERENT","Swiss furniture maker vs Palo Alto AI infrastructure company"),
("Akili","Akili Interactive Labs"):("SAME","both are the EndeavorRx digital therapeutics company (Akili Interactive), acquired by Virtual Therapeutics in 2024"),
("Beren Therapeutics P.B.C","Beren Therapeutics"):("SAME","legal-form suffix of the same US biotech"),
("Bianalisi S.p.A","Bianalisi"):("SAME","legal-form suffix of the same Italian diagnostics network"),
("Cornerstone Chemical","Cornerstone"):("DIFFERENT","US chemical maker vs UK mobile-mast company"),
("Fundamental Research Labs","Fundamental"):("DIFFERENT","Shortcut agent maker (fundamentalresearchlabs.com) vs AI lab for tabular foundation models"),
("SESAC","SESAC Music Group"):("SAME","SESAC is now called SESAC Music Group"),
("The Vita Group","Vita Group"):("SAME","both the Manchester-founded polyurethane foam maker (record lists Vita Group as alias)"),
("The Vita Group","Vita Green"):("DIFFERENT","UK foam maker vs unrelated Vita Green"),
("Ampere Vehicles","Ampere"):("SAME","older Ampere row is the Indian EV maker of Greaves Cotton, i.e. Ampere Vehicles"),
("Beacon Pointe Advisors","Beacon Pointe"):("SAME","same Newport Beach wealth manager"),
("Bloom Procurement Services","Bloom"):("DIFFERENT","UK procurement services vs UK embedded-finance fintech"),
("Voltbek Home Appliances (Voltas Beko)","Beko"):("SUBSIDIARY","Voltas-Arçelik joint venture selling under the Beko brand; consistent with earlier Voltas Beko decision"),
("Meghna Group","Meghna Group of Industries"):("DIFFERENT","bicycle and auto conglomerate (meghnagroup.biz) vs the food group MGI on the master"),
("Mixup","Ishop & Mixup"):("SAME","master row is the Mexican iShop/Mixup retail group; mixup.com is its Mixup chain (same brand)"),
("MidOcean Partners","Midocean"):("DIFFERENT","US private equity firm vs Dutch promotional-gifts wholesaler"),
("MidOcean Partners","MidOcean Energy"):("DIFFERENT","US PE firm vs EIG's LNG company"),
("Ascend","Ascend Learning"):("DIFFERENT","CPA-firm platform vs healthcare learning company"),
("AIIM Choices","AIIM"):("DIFFERENT","Australian NDIS plan manager vs African infrastructure PE manager"),
("Echelon","Echelon Data Centres"):("DIFFERENT","Saudi AI start-up vs Irish data-centre developer"),
("Kargo Technologies","Kargo"):("DIFFERENT","Indonesian trucking logistics vs New York ad-tech"),
("Amity","Amity Education"):("DIFFERENT","Thai software group vs Indian university group"),
("RT Deposit Solutions","Deposit Solutions"):("DIFFERENT","GTCR portfolio company vs German deposits platform owned by Raisin"),
("Casa Optima","Optima"):("DIFFERENT","Italian gelato ingredients vs German packaging machines"),
("CLS Management Services","CLS Group"):("DIFFERENT","US land/right-of-way services vs FX settlement utility"),
("Triton Power","Triton Partners"):("DIFFERENT","UK power generator; record shows no Triton Partners ownership"),
("Lotte MCC","Lotte Hotel"):("DIFFERENT","sister Lotte group affiliates, neither owns the other"),
("Lotte Asahi Liquor","Lotte Hotel"):("DIFFERENT","sister Lotte group affiliates, neither owns the other"),
("Lotte Ineos Chemical","Lotte Hotel"):("DIFFERENT","sister Lotte group affiliates, neither owns the other"),
("Hamilton Thorne","Hamilton"):("DIFFERENT","IVF lab supplier vs master Hamilton (medical-device cluster)"),
("Hamilton Thorne","Thorne"):("DIFFERENT","IVF lab supplier vs supplements brand"),
("Gemma","Gemma Power Systems"):("DIFFERENT","Lithuanian nursing hospital vs US power EPC contractor"),
("Regent Rv","Regent Motors"):("DIFFERENT","Australian caravan maker vs unrelated Regent Motors"),
("Recover Nordic","Nordic Capital"):("DIFFERENT","damage-remediation group owned by EQT/Pangea, not Nordic Capital"),
("Adora","Adora Cruises"):("DIFFERENT","Australian AI start-up vs Chinese cruise line"),
("Makro Supermarket","Makro (South America)"):("DIFFERENT","Uzbek supermarket chain vs SHV's South American Makro"),
("Iconix Entertainment","Iconix International"):("DIFFERENT","Korean animation studio vs US brand-licensing firm"),
("Madison Dearborn Partners","Madison Air"):("DIFFERENT","PE firm vs Madison Industries' HVAC group"),
("Sola Payments (formerly Fidelity Payment Services)","Fidelity Investments"):("DIFFERENT","independent payments processor, no Fidelity ownership"),
("Sola Payments (formerly Fidelity Payment Services)","Fidelity International"):("DIFFERENT","independent payments processor, no Fidelity ownership"),
("Vietnam Air Services Company","VinFast Vietnam JSC"):("DIFFERENT","Vietnam Airlines' aviation services unit vs EV maker"),
}
out=open('dec_master_23.jsonl','a')
n=0
for l in open('pairs_rest.txt'):
    if not l.strip(): continue
    p=[x.strip() for x in l.split('|')]
    a,b=p[0],p[1]
    d,w=O.get((a,b),("DIFFERENT","unrelated companies sharing a word (%s, %s)"%(p[3] or 'country n/a',p[4])))
    out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+"\n"); n+=1
print(n)
import collections
