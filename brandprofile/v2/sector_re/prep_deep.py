"""prep_deep.py [task keys ...]   (system python is enough)
Round 2 of the luxury real estate research (1 Dec 2026): small, deep assignments of about seven named developers per researcher.
For each task writes din_<task>.jsonl (each company with what the project already holds: seed hints, duplicate check, public-workbook
row, and the best existing record: a first-pass record of round 1 if there is one, else the November research record) and
prompts/<task>.txt. Without arguments it prepares every task; with task keys only those (run it again right before a launch so the
newest round 1 records are included)."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from register import norm, loose, aliases
T = {
 'd_uae_a': ('UAE', 'Emaar Properties; Sobha Realty; Binghatti; OMNIYAT; Ellington Properties; Dar Global; Select Group'),
 'd_uae_b': ('UAE', 'Dubai Holding Real Estate; Majid Al Futtaim; Arada; Azizi Developments; Danube Properties; Al Habtoor Group; MAG Group Holding (MAG of Life, Keturah)'),
 'd_uae_c': ('UAE', 'Modon Holding; Eagle Hills; Bloom Holding; IMKAN Properties; Wasl Properties; Samana Developers; AHS Properties'),
 'd_gulf_a': ('Gulf (Qatar, Kuwait, Bahrain, Oman)', 'Qatari Diar; United Development Company (The Pearl); Msheireb Properties; Barwa Real Estate; Mabanee; Diyar Al Muharraq; Omran Group'),
 'd_saudi_a': ('Saudi Arabia', 'ROSHN Group; Diriyah Company; Red Sea Global; New Murabba Development Company; King Abdullah Financial District (KAFD DMC); Qiddiya Investment Company; NEOM'),
 'd_saudi_b': ('Saudi Arabia', 'Dar Al Arkan; Retal Urban Development; Jabal Omar Development; Umm Al Qura for Development and Construction (Masar); Cenomi Centers; Kingdom Holding; Ajdan Real Estate Development'),
 'd_egyaf_a': ('Egypt and Africa', 'Talaat Moustafa Group; Palm Hills Developments; SODIC; Emaar Misr; Ora Developers; Mountain View; Orascom Development Holding'),
 'd_egyaf_b': ('Egypt and Africa', 'Hassan Allam Properties; Madinet Masr; Tatweer Misr; Hyde Park Developments; Marakez; Amdec Group; Eko Atlantic (South Energyx Nigeria, Chagoury Group)'),
 'd_turkey_a': ('Europe and Turkey', 'Emlak Konut GYO; Rönesans Gayrimenkul Yatırım; Torunlar GYO; Nef; Folkart; Tahincioğlu; Zorlu Property'),
 'd_india_a': ('India and South Asia', 'DLF; Macrotech Developers (Lodha); Godrej Properties; Oberoi Realty; Prestige Estates Projects; Phoenix Mills; Brigade Enterprises'),
 'd_india_b': ('India and South Asia', 'Embassy Group; K Raheja Corp; M3M India; Hiranandani Group; Piramal Realty; Panchshil Realty; Adani Realty'),
 'd_india_c': ('India and South Asia', 'Kalpataru; Sobha Ltd; Keystone Realtors (Rustomjee); Sunteck Realty; Runwal Group; Tata Realty and Infrastructure; Max Estates'),
 'd_china_a': ('China, Hong Kong, Taiwan', 'Sun Hung Kai Properties; Henderson Land Development; CK Asset Holdings; Swire Properties; Hongkong Land; Wharf Real Estate Investment Company; Hang Lung Properties'),
 'd_china_b': ('China, Hong Kong, Taiwan', 'Sino Land; Kerry Properties; New World Development; Wheelock and Company; Nan Fung Group; Chinachem Group; Great Eagle Holdings'),
 'd_china_c': ('China, Hong Kong, Taiwan', 'China Resources Land; Longfor Group; China Overseas Land & Investment; Greentown China; Shui On Land; China Jinmao; Highwealth Construction'),
 'd_jpkr_a': ('Japan and South Korea', 'Mitsui Fudosan; Mitsubishi Estate; Sumitomo Realty & Development; Tokyu Fudosan Holdings; Nomura Real Estate Holdings; Mori Building; Mori Trust'),
 'd_jpkr_b': ('Japan and South Korea', 'Hulic; Tokyo Tatemono; Sekisui House; Lotte Property & Development; Samsung C&T; Hyundai Engineering & Construction; DL E&C'),
 'd_sea_a': ('South-East Asia', 'CapitaLand Investment; City Developments Limited; UOL Group; GuocoLand; Far East Organization; Frasers Property; Pontiac Land Group'),
 'd_sea_b': ('South-East Asia', 'SC Global Developments; Hong Leong Holdings; SP Setia; Sime Darby Property; Sunway; Pavilion Group (Kuala Lumpur Pavilion); IOI Properties Group'),
 'd_sea_c': ('South-East Asia', 'Sansiri; Central Pattana; AP (Thailand); Ananda Development; MQDC (Magnolia Quality Development Corporation); One Bangkok (TCC Assets / Frasers Property); Siam Piwat'),
 'd_sea_d': ('South-East Asia', 'Asset World Corporation; Raimon Land; Singha Estate; Ciputra Development; Sinar Mas Land; Pakuwon Jati; Agung Sedayu Group'),
 'd_sea_e': ('South-East Asia', 'Ayala Land; SM Prime Holdings; Megaworld; Rockwell Land; Robinsons Land; Federal Land; Century Properties Group'),
 'd_sea_f': ('South-East Asia', 'Vinhomes; Masterise Group (Masterise Homes); Sun Group; Ecopark; SonKim Land; Shang Properties; BIM Group (BIM Land)'),
 'd_anz_a': ('Australia and New Zealand', 'Lendlease; Mirvac; Stockland; Meriton Group; Crown Group; Gurner Group; Cbus Property'),
 'd_anz_b': ('Australia and New Zealand', 'Aqualand; Walker Corporation; Scentre Group; Vicinity Centres; Dexus; Crown Resorts (Crown Residences); Winton Land'),
 'd_uk_a': ('UK and Ireland', 'Berkeley Group; Landsec; British Land; Shaftesbury Capital; Great Portland Estates; Derwent London; Grosvenor'),
 'd_uk_b': ('UK and Ireland', 'Canary Wharf Group; Cadogan; Howard de Walden Estate; The Crown Estate; Ballymore; Battersea Power Station Development Company; Reuben Brothers'),
 'd_uk_c': ('UK and Ireland', 'Finchatton; CPC Group (Candy); Almacantar; Native Land; Qatari Diar Europe (Chelsea Barracks); Northacre; Cain International'),
 'd_europe_a': ('Europe and Turkey', "SAM L'Anse du Portier (Mareterra); Groupe Marzocco; Société des Bains de Mer (Monte-Carlo SBM); Unibail-Rodamco-Westfield; Gecina; Altarea (Cogedim); Emerige"),
 'd_europe_b': ('Europe and Turkey', 'Swiss Prime Site; Andermatt Swiss Alps; COIMA; Smeralda Holding (Costa Smeralda); Generali Real Estate (CityLife); Ralf Schmitz; ECE Group'),
 'd_europe_c': ('Europe and Turkey', 'Merlin Properties; Inmobiliaria Colonial; Metrovacesa; Mabel Capital; Sierra Blanca Estates; La Zagaleta; Vanguard Properties'),
 'd_europe_d': ('Europe and Turkey', 'Lamda Development; TEMES (Costa Navarino); Pafilia; Cybarco (Lanitis Group); Porto Montenegro (Adriatic Marinas); One United Properties; Penta Real Estate'),
 'd_usa_a': ('United States', 'Related Companies; Tishman Speyer; Extell Development; Silverstein Properties; Vornado Realty Trust; SL Green Realty; Brookfield Properties'),
 'd_usa_b': ('United States', 'The Durst Organization; Witkoff Group; Naftali Group; JDS Development Group; Toll Brothers; Simon Property Group; Starwood Capital Group'),
 'd_usa_c': ('United States', 'Related Group; Fortune International Group; Dezer Development; Terra; G&G Business Developments (Aston Martin Residences); Fontainebleau Development; Tavistock Development Company'),
 'd_usa_d': ('United States', 'Irvine Company; Caruso; Hines; Howard Hughes Holdings; Discovery Land Company; Macerich; Crescent Real Estate'),
 'd_canada_a': ('Canada', 'Westbank; Concord Pacific; Bosa Development; Tridel; Oxford Properties; Cadillac Fairview; Lanterra Developments'),
 'd_latam_a': ('Latin America and Caribbean', 'Thor Urbana; Be Grand; Grupo Sordo Madaleno; Fibra Danhos; RLH Properties; Grupo Vidanta; Fibra Uno'),
 'd_latam_b': ('Latin America and Caribbean', 'JHSF; Cyrela; Multiplan; Iguatemi; EZTEC; FG Empreendimentos (Senna Tower); Embraed'),
 'd_latam_c': ('Latin America and Caribbean', 'Consultatio; IRSA; Parque Arauco; Grupo Puntacana; Cap Cana; Dart Real Estate (Camana Bay); Empresas Bern'),
 'd_fix_a': ('Catch-up (several markets)', 'Mori Building; Siam Piwat; Hines; The Trump Organization; RAK Properties; London Gate; Ohana Development'),      # Mori Building and Siam Piwat were left out for being on the master (wrong: the deep brief did not yet say a master name stays); Hines for want of a luxury page
}
def jl(p): return [json.loads(l) for l in open(p, encoding='utf-8') if l.strip().startswith('{')]
def keys(n): return {k for a in aliases(n) for k in (norm(a), loose(a)) if len(k) >= 3}
def main(only):
    seed = {}; have = {}; first = {}
    for p in glob.glob(os.path.join(HERE, 'in_re*.jsonl')):
        for d in jl(p):
            for k in keys(d['name']): seed.setdefault(k, d)
    for p in glob.glob(os.path.join(HERE, 'have_re*.jsonl')):
        for d in jl(p):
            for n in [d['name']] + list(d.get('aliases') or []):
                for k in keys(str(n)): have.setdefault(k, d)
    for p in glob.glob(os.path.join(HERE, 're*.jsonl')):
        for d in jl(p):
            for k in keys(d['name']): first.setdefault(k, d)
    for t, (market, names) in T.items():
        if only and t not in only: continue
        rows = []
        for n in [x.strip() for x in names.split(';') if x.strip()]:
            s = next((seed[k] for k in keys(n) if k in seed), {}); f = next((first[k] for k in keys(n) if k in first), None); h = next((have[k] for k in keys(n) if k in have), None)
            r = {'name': n, 'country_hint': s.get('country_hint', ''), 'listing_hint': s.get('listing_hint', ''), 'check': s.get('check', 'run check.py')}
            if s.get('have_public'): r['have_public'] = s['have_public']
            if f: r['existing_record'] = f; r['existing_record_is'] = 'a first-pass record written today: thin, to be checked and deepened'
            elif h: r['existing_record'] = h; r['existing_record_is'] = 'the November research record: keep its sourced facts, refresh and extend'
            rows.append(r)
        with open(os.path.join(HERE, f'din_{t}.jsonl'), 'w', encoding='utf-8') as f_:
            for r in rows: f_.write(json.dumps(r, ensure_ascii=False) + '\n')
        open(os.path.join(HERE, 'prompts', t + '.txt'), 'w', encoding='utf-8').write(f"""KEY: {t}
MARKET: {market}
WebSearch limit: 12 in total (WebFetch is not limited).

Read /home/user/rg42/brandprofile/v2/sector_re/brief_deep.md and do exactly what it says.
Your input is /home/user/rg42/brandprofile/v2/sector_re/din_{t}.jsonl: {len(rows)} named developers ({'; '.join(r['name'] for r in rows)}).
Write {t}.jsonl (one deep record per developer), dleft_{t[2:]}.jsonl, df1_{t[2:]}.jsonl and dnotes_{t[2:]}.txt in the same folder.
Today is 1 December 2026.
""")
        print(t, len(rows), '| with a first-pass record', sum(1 for r in rows if 'first-pass' in r.get('existing_record_is', '')), '| with a November record', sum(1 for r in rows if 'November' in r.get('existing_record_is', '')), '| public row', sum(1 for r in rows if r.get('have_public')))
if __name__ == '__main__':
    main(set(sys.argv[1:]))
