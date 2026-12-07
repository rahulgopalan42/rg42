import json
D="DIFFERENT"
spec={
4:("SAME","same Brazilian distributor, name variant"),
9:(D,"Wuchan Zhongda's dealer arm vs separate Zhongda United construction holding"),
16:("SAME","Yiche is Bitauto's current name"),
17:(D,"Henan aluminium producer unrelated to Dalian Wanda"),
18:("SUBSIDIARY","leasing arm of Garanti BBVA"),
30:("SAME","same Turkish company, brand Belkis in brackets"),
31:("SAME","same Turkish company, full name in brackets"),
32:("SUBSIDIARY","Kabaya Foods is a company of the Life Design Kabaya holding group"),
36:(D,"Rodez car dealer group vs Castres pharma group"),
37:(D,"state provincial investor vs private Shanxi Mindong group"),
38:(D,"state provincial investor vs private Haiyan energy group"),
39:("SAME","Qunar and Qunar.com are one company"),
49:("SAME","same Colombian poultry company"),
51:(D,"Mirait One-owned contractor vs department store chain"),
55:("SAME","same Turkish defence company, legal-name variant"),
56:(D,"Henan aluminium producer vs Wanda sports unit"),
63:(D,"Banque Misr vs state insurer under Misr Insurance Holding"),
64:(D,"historic Banque Misr foundation, now separate state textile company"),
65:(D,"historic Banque Misr foundation, now separate state travel company"),
79:(D,"sister subsidiaries of Aero Engine Corporation of China, not one company"),
99:("SAME","Bucharest Airports is the CNAB trading name"),
103:(D,"Chinese aero-engine unit vs Australian education agency"),
104:(D,"industrial gas firm vs regional bank"),
106:(D,"Bucharest tobacco retailer vs Miercurea Ciuc tobacco wholesaler, separate entities"),
116:("SAME","same Indian state energy-efficiency company"),
117:("SUBSIDIARY","renewable power arm of Eksim Holding"),
120:(D,"Hubei provincial investor vs co-operative supermarket operator"),
121:(D,"state airline vs state airport operator, separate companies"),
5:("UNSURE","MPC Kinetic Holdings (Brisbane) not tied to Kinetic bus group on any page checked"),
}
lines=[l.rstrip("\n") for l in open("within_09") if l.strip()]
out=open("dec_within_09.jsonl","w")
for i,l in enumerate(lines):
    p=[x.strip() for x in l.split("|")]
    a,b=p[1],p[4]
    d,w=spec.get(i,(D,"unrelated companies sharing a common word"))
    out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+"\n")
out.close()
from collections import Counter
print(len(lines),Counter(json.loads(x)["decision"] for x in open("dec_within_09.jsonl")))
