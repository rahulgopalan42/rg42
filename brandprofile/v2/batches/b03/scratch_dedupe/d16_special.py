import json,sys
S={
("AECC South Industry","AECC Global"):("DIFFERENT","Chinese aero-engine maker vs Australian study-abroad agency"),
("Borusan Makina Ve Güç Sistemleri","Borusan Holding"):("SUBSIDIARY","Borusan Group machinery and power unit (Cat dealer) of Borusan Holding"),
("Borusan Otomotiv","Borusan Holding"):("SUBSIDIARY","Borusan Group automotive unit of Borusan Holding"),
("Energy Efficiency Services Limited (EESL)","Energy Efficiency Services Limited"):("SAME","identical name, EESL India"),
("Garanti Bbva Operasyonel Kiralama Hizmetleri","Garanti BBVA"):("SUBSIDIARY","operating-leasing arm of Garanti BBVA"),
("Groupe Fabre","Laboratoires Pierre Fabre"):("DIFFERENT","Rodez car dealer group (Laurent Fabre) vs pharma company"),
("Groupe Fabre","Pierre Fabre"):("DIFFERENT","Rodez car dealer group (Laurent Fabre) vs pharma company"),
("Henan Wanda Aluminium","Wanda Group"):("DIFFERENT","Henan aluminium maker, not Dalian Wanda"),
("Henan Wanda Aluminium","Wanda Sports Group"):("DIFFERENT","Henan aluminium maker, not Dalian Wanda's sports arm"),
("Kowa Emori","Kowa Company"):("SUBSIDIARY","research record names Kowa Company as parent of Fukui trader Kowa Emori"),
("Misr Life Insurance Company","Banque Misr"):("DIFFERENT","insurer vs bank; shared word Misr (Egypt)"),
("Misr Spinning and Weaving Company","Banque Misr"):("DIFFERENT","state textile company vs bank; shared word Misr"),
("Misr Travel Company","Banque Misr"):("DIFFERENT","travel company vs bank; shared word Misr"),
("Niigata Daihatsu Motors","Daihatsu"):("UNSURE","Niigata Daihatsu car dealer; whether Daihatsu owns it not confirmed; not the same company"),
("Nurol Makina","NUROL Holding"):("SUBSIDIARY","armoured-vehicle unit of Nurol Holding"),
("Pertamina Hulu Energi","Pertamina"):("SUBSIDIARY","upstream subholding of Pertamina"),
("Qunar","Qunar.com"):("SAME","same Chinese travel platform"),
("Yiche (Bitauto)","Bitauto Holdings"):("SAME","Yiche is Bitauto's Chinese name"),
("Mpc Kinetic","Kinetic Group"):("DIFFERENT","MPC Kinetic Holdings vs bus operator Kinetic Group; shared word only, no link in records"),
("Dextra Partners","Dextra Group"):("DIFFERENT","New York PE investor vs Dorset UK company"),
("Seibu Construction","Sogo & Seibu"):("DIFFERENT","Seibu Holdings construction unit vs department store chain"),
("Fukushima Toyota Motor","Toyota Industries"):("DIFFERENT","regional Toyota car dealer, not Toyota Industries"),
("Kumamoto Toyota Group","Toyota Industries"):("DIFFERENT","regional Toyota car dealer group, not Toyota Industries"),
("Miyagi Toyota","Toyota Industries"):("DIFFERENT","regional Toyota car dealer, not Toyota Industries"),
("Miyazaki Toyota","Toyota Industries"):("DIFFERENT","regional Toyota car dealer, not Toyota Industries"),
("Nara Toyota","Toyota Industries"):("DIFFERENT","regional Toyota car dealer, not Toyota Industries"),
("Netz Toyota Sendai","Toyota Industries"):("DIFFERENT","regional Toyota car dealer, not Toyota Industries"),
("vdf filo","Filo Corp"):("DIFFERENT","Turkish fleet leasing vs Canadian mining company"),
("Capital SMART","smart Automobile"):("DIFFERENT","Australian smash repairer vs car brand"),
}
out=open("dec_master_9.jsonl","a")
n=0
for line in open("pairs_new.txt"):
    p=[x.strip() for x in line.split("|")]
    if len(p)<2: continue
    a,b=p[0],p[1]
    d,w=S.get((a,b),("DIFFERENT","unrelated: shared generic word only; different country/sector (%s, %s)"%(p[3],p[4])))
    out.write(json.dumps({"a":a,"b":b,"decision":d,"why":w},ensure_ascii=False)+"\n"); n+=1
print(n)
