import json
O={
("West Shore Home","West Shore"):("DIFFERENT","home remodeller vs Boston real estate investor"),
("Marathon Asset Management","Marathon Asset Management (London)"):("DIFFERENT","US credit manager (marathonfund.com) vs independent London equity manager (marathon.co.uk)"),
("Air Nostrum","Air Nostrum Engineering And Maintenance Operations"):("PARENT","second is Air Nostrum's aircraft maintenance subsidiary per its record"),
("Haven","Haven Studios"):("DIFFERENT","UK holiday parks vs Sony game studio"),
("Altaïr (groupe de distribution automobile)","Groupe Altaïr"):("UNSURE","second is an unidentified Eurazeo-list name; the dealer group's alias is Groupe Altaïr but no page links them"),
("Altair Advisers","Groupe Altaïr"):("DIFFERENT","US wealth adviser vs French-named Eurazeo holding"),
("Conterra Ultra Broadband","Conterra Broadband Services"):("SAME","same US fibre company (conterra.com), renamed"),
("Unicom Holding","Unicom Tranzit"):("PARENT","Unicom Tranzit is the rail freight arm of Unicom Group per its record"),
("Bayshore HealthCare","Bayshore #2"):("UNSURE","second is an unidentified borrower name in a BDC filing"),
("Tree Digital","Tree Digital Insurance Agency"):("SAME","same Saudi digital insurance agency (alias match)"),
("Bertin Technologies","Bertin Ergonomie"):("DIFFERENT","instrumentation group vs dental seating maker"),
("Become","become.1"):("DIFFERENT","Israeli SMB lending platform vs German benefits start-up"),
("Capsule Japan","Capsule"):("DIFFERENT","Japanese DBJ portfolio company vs US digital pharmacy"),
("Swell","Swell Energy"):("DIFFERENT","drinkware brand vs solar-battery installer"),
("FirstLight Home Care","FirstLight"):("DIFFERENT","home-care franchise vs FirstLight Fiber network"),
("Merrill","Toppan Merrill"):("DIFFERENT","Bank of America's Merrill Lynch vs Toppan's former Merrill Corp units"),
("The Vita Group","Vita Group"):("SAME","same Manchester polyurethane foam maker"),
("Kayne Anderson Rudnick Investment Mgmt.","Kayne Anderson"):("DIFFERENT","KAR is a Virtus affiliate; Kayne Anderson Capital Advisors is a separate firm"),
("Spark Education (火花思维)","Spark Education Group"):("UNSURE","similar business; Singapore site has no content to confirm a link to Huohua Siwei"),
("SeAH Changwon Integrated Special Steel","SeAH M&S"):("DIFFERENT","separate sister companies of the SeAH group, neither owns the other"),
("Bianalisi S.p.A","Bianalisi"):("SAME","same Italian diagnostics group"),
("SESAC","SESAC Music Group"):("SAME","alias match, same US performing-rights group"),
("Beren Therapeutics P.B.C","Beren Therapeutics"):("SAME","same name with legal suffix P.B.C."),
("Akili","Akili Interactive Labs"):("SAME","Akili Interactive, the US digital therapeutics company"),
("Fundamental Research Labs","Fundamental"):("DIFFERENT","Shortcut agent maker vs tabular foundation-model company"),
("Ampere Vehicles","Ampere"):("SAME","Indian Ampere electric scooters (Greaves Electric Mobility)"),
("Beacon Pointe Advisors","Beacon Pointe"):("SAME","same Newport Beach wealth adviser (alias match)"),
("Stuart Turner (Iguazu Midco 1 group)","Stuart Turner"):("SAME","same UK shower-pump maker"),
("Voltbek Home Appliances (Voltas Beko)","Beko"):("SUBSIDIARY","Voltas-Arçelik joint venture selling under the Beko brand (Arçelik minority owner)"),
("Voltbek Home Appliances (Voltas Beko)","Beko B.V."):("DIFFERENT","Indian JV is not owned by the European Beko entity; related only through Arçelik"),
("Bed Bath","Bed Bath 'N' Table"):("DIFFERENT","US BDC borrower vs Australian family retailer"),
("Bed Bath","American Bath Group"):("DIFFERENT","borrower name starts 'Bed Bath', not American Bath"),
("MidOcean Partners","Midocean"):("DIFFERENT","US PE firm vs Dutch promotional-goods wholesaler"),
("MidOcean Partners","MidOcean Energy"):("DIFFERENT","US PE firm vs EIG's LNG company"),
("Kargo Technologies","Kargo"):("DIFFERENT","Indonesian logistics vs US ad-tech"),
("Riverstone Holdings","RiverStone International"):("DIFFERENT","US energy PE vs UK insurance run-off group"),
("Shinsegae Food","Shinsegae Simon"):("DIFFERENT","separate Shinsegae-group companies, neither owns the other"),
("WAGNER Group (J. Wagner GmbH)","Johann Baptist Wagner"):("DIFFERENT","paint-spray maker vs Bavarian fuel distributor"),
("Vaasan Sähkö","VAASAN Oy"):("DIFFERENT","Vaasa electricity utility vs bakery group"),
("Enza Zaden","enza"):("DIFFERENT","Dutch seed breeder vs fintech start-up"),
("Unica","Unica Fresh"):("DIFFERENT","Dutch technical services vs Spanish produce co-operative"),
("Harrison Group (hotels)","Harrison SD Holdings Limited"):("DIFFERENT","US hotel group vs Oxfordshire holding company"),
("Grays","Harris Holdings (Grays) Limited"):("DIFFERENT","Australian auction site vs Essex holding company"),
("AIIM Choices","AIIM"):("DIFFERENT","Australian NDIS plan manager vs African infrastructure PE"),
("Carey Group (Carey Mining)","Carey Group"):("DIFFERENT","Australian mining contractor vs UK Carey Group"),
("Triton Partners","Triton Power"):("DIFFERENT","PE firm vs UK power generator"),
("Triton Power","Triton International"):("DIFFERENT","UK power generator vs Bermuda container lessor"),
}
out=open('dec_within_24.jsonl','w')
n=0
from collections import Counter
c=Counter()
for l in open('within_rest.txt'):
    if not l.strip(): continue
    p=[x.strip() for x in l.split('|')]
    a,ca,b,cb=p[1],p[2],p[4],p[5]
    d,w=O.get((a,b),("DIFFERENT","unrelated businesses sharing a common word ("+(ca or "country n/a")+" / "+(cb or "country n/a")+")"))
    out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+"\n"); n+=1; c[d]+=1
used=set()
print(n,c)
lines=[tuple(x.strip() for x in l.split('|'))[1:5:3] for l in open('within_rest.txt') if l.strip()]
print([k for k in O if k not in set(lines)])
