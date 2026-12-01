"""tasks.py: the research assignments for the computer networking products list (user request of 1 Dec 2026: "COMPUTER NETWORKING
PRODUCTS TOP 100", "ACROSS ALL TYPES OF COMPANIES"). Seven named companies per researcher (a Sonnet researcher stops after three to
five minutes, so an assignment has to be small). Every name and hint was written from general knowledge and from what the project
already holds: LEADS ONLY, the researcher confirms everything on a page. Format: 'Name | hint; Name | hint; ...'.
SEGMENTS are the kinds of company the list covers; a task's segment is the default for its companies (the researcher may correct it)."""
SEGMENTS = ['Enterprise and Data-Centre Networking', 'Consumer and Small-Business Networking', 'Optical Networking and Components', 'Network Silicon and AI Networking',
            'Network Security', 'Cloud Networking and Network Software', 'Broadband Access and Customer Equipment', 'Wireless and Mobile Infrastructure',
            'IoT and Industrial Networking', 'Cabling and Connectivity', 'Test, Monitoring and Assurance', 'Distribution and Integration', 'Contract Manufacturing of Network Equipment']
T = {
 'n01_ent_majors': (0, 'Cisco Systems | US, listed; Arista Networks | US, listed; Hewlett Packard Enterprise (HPE Aruba Networking, Juniper Networks) | US, listed; Extreme Networks | US, listed; F5 | US, listed; Ubiquiti | US, listed; NETGEAR | US, listed'),
 'n02_china_majors': (0, 'Huawei | China, employee-owned; H3C (New H3C Group) | China, subsidiary of Unisplendour; ZTE | China, listed; Ruijie Networks | China, listed; TP-Link Systems | US and China, private; Tenda (Shenzhen Tenda Technology) | China, private; Sangfor Technologies | China, listed'),
 'n03_ent_mid': (0, 'Alcatel-Lucent Enterprise | France, private; Allied Telesis | Japan, listed; Zyxel Group (Unizyx Holding) | Taiwan, listed; D-Link | Taiwan, listed; DrayTek | Taiwan, private; EnGenius (Senao Networks) | Taiwan; Cambium Networks | US, listed'),
 'n04_smb_private': (1, 'MikroTik | Latvia, private; Teltonika | Lithuania, private; Peplink (Plover Bay Technologies) | Hong Kong, listed; LANCOM Systems | Germany, subsidiary of Rohde & Schwarz; AVM (FRITZ!) | Germany, private; Linksys | US, private; Grandstream Networks | US, private'),
 'n05_consumer': (1, 'Synology | Taiwan, private; QNAP Systems | Taiwan, private; Buffalo (Melco Holdings) | Japan; Elecom | Japan, listed; devolo | Germany, private; eero | US, subsidiary of Amazon; Plume Design | US, venture-backed'),
 'n06_optical_modules': (2, 'Ciena | US, listed; Coherent Corp | US, listed; Lumentum | US, listed; Applied Optoelectronics | US, listed; Zhongji InnoLight | China, listed; Eoptolink Technology | China, listed; Accelink Technologies | China, listed'),
 'n07_optical_asia': (2, 'FiberHome Telecommunication Technologies | China, listed, state-controlled; YOFC (Yangtze Optical Fibre and Cable) | China, listed; Hengtong Optic-Electric | China, listed; Jiangsu Zhongtian Technology (ZTT) | China, listed; Sterlite Technologies (STL) | India, listed; HFCL | India, listed; Tejas Networks | India, listed'),
 'n08_access_optical': (6, 'Adtran | US, listed; Calix | US, listed; Ribbon Communications | US, listed; Ekinops | France, listed; Harmonic | US, listed; Padtec | Brazil, listed; Smartoptics | Norway, listed'),
 'n09_photonics_private': (2, 'Source Photonics | US and China, private; Ayar Labs | US, venture-backed; Lightmatter | US, venture-backed; Ranovus | Canada, venture-backed; DustPhotonics | Israel, venture-backed; PacketLight Networks | Israel, private; Celestial AI | US, venture-backed (reported sold to Marvell: confirm)'),
 'n10_silicon': (3, 'Broadcom | US, listed; Marvell Technology | US, listed; MediaTek | Taiwan, listed; Realtek Semiconductor | Taiwan, listed; MaxLinear | US, listed; Credo Technology | US, listed; Astera Labs | US, listed'),
 'n11_ai_networking': (3, 'DriveNets | Israel, venture-backed; Arrcus | US, venture-backed; Cornelis Networks | US, venture-backed; Xsight Labs | Israel, venture-backed; Nexthop AI | US, venture-backed; Aria Networks | US, venture-backed; MACOM | US, listed'),
 'n12_security_majors': (4, 'Palo Alto Networks | US, listed; Fortinet | US, listed; Check Point Software | Israel, listed; Zscaler | US, listed; Cloudflare | US, listed; A10 Networks | US, listed; Radware | Israel, listed'),
 'n13_security_private': (4, 'SonicWall | US, private equity; WatchGuard Technologies | US, private equity; Barracuda Networks | US, private equity; Sophos | UK, private equity; Netskope | US (reported listed in 2025: confirm); Cato Networks | Israel, venture-backed; Versa Networks | US, venture-backed'),
 'n14_security_infra': (4, 'Forcepoint | US, private equity; Stormshield | France, subsidiary of Airbus; Hillstone Networks | China, listed; Infoblox | US, private equity; BlueCat Networks | Canada, private equity; Gigamon | US, private equity; NETSCOUT | US, listed'),
 'n15_cloud_networking': (5, 'Aryaka | US, venture-backed; Aviatrix | US, venture-backed; Alkira | US, venture-backed; Nile | US, venture-backed; Meter | US, venture-backed; Tailscale | Canada, venture-backed; Megaport | Australia, listed'),
 'n16_network_software': (5, 'Riverbed Technology | US, private equity; SolarWinds | US (reported taken private in 2025: confirm); Kentik | US, venture-backed; ExtraHop | US, private equity; Paessler | Germany, private equity; Corelight | US, venture-backed; Forward Networks | US, venture-backed'),
 'n17_cpe_majors': (6, 'Vantiva | France, listed; Sagemcom | France, private; Sercomm | Taiwan, listed; Arcadyan Technology | Taiwan, listed; Accton Technology | Taiwan, listed; WNC (Wistron NeWeb) | Taiwan, listed; Askey Computer | Taiwan, subsidiary of ASUS'),
 'n18_cpe_odm': (6, 'Gemtek Technology | Taiwan, listed; Alpha Networks | Taiwan, listed; UfiSpace | Taiwan, private; Shenzhen Gongjin Electronics | China, listed; Airties | Turkey, private equity; Humax | South Korea, listed; Vecima Networks | Canada, listed'),
 'n19_wireless_majors': (7, 'Ericsson | Sweden, listed; Nokia | Finland, listed; Mavenir | US, private; Ceragon Networks | Israel, listed; Aviat Networks | US, listed; Gilat Satellite Networks | Israel, listed; Parallel Wireless | US, venture-backed'),
 'n20_iot_modules': (8, 'Quectel Wireless Solutions | China, listed; Fibocom Wireless | China, listed; Telit Cinterion | private; Digi International | US, listed; Inseego | US, listed; Lantronix | US, listed; u-blox | Switzerland (reported taken private in 2025: confirm)'),
 'n21_wireless_private': (7, 'Tarana Wireless | US, venture-backed; Celona | US, venture-backed; Pivotal Commware | US, venture-backed; Airspan Networks | US, private; Baicells Technologies | China, private; JMA Wireless | US, private; Comba Telecom | Hong Kong, listed'),
 'n22_industrial': (8, 'Moxa | Taiwan, private; Advantech | Taiwan, listed; HMS Networks | Sweden, listed; Ependion (Westermo) | Sweden, listed; Black Box | US and India; PLANET Technology | Taiwan, listed; Phoenix Contact | Germany, private'),
 'n23_test': (10, 'Keysight Technologies | US, listed; VIAVI Solutions | US, listed; EXFO | Canada, private; Anritsu | Japan, listed; Rohde & Schwarz | Germany, private; NetAlly | US, private; Spirent Communications | UK (reported bought by Keysight: confirm)'),
 'n24_china_other': (0, 'Maipu Communication Technology | China; DPtech (Hangzhou DPtech Technologies) | China, listed; Raisecom Technology | China, listed; Suzhou Centec Communications | China, listed; Topsec Technologies | China, listed; Venustech Group | China, listed; Yealink Network Technology | China, listed'),
 'n25_japan_korea': (0, 'NEC | Japan, listed; Fujitsu (1FINITY network business) | Japan, listed; Furukawa Electric | Japan, listed; Sumitomo Electric Industries | Japan, listed; Fujikura | Japan, listed; APRESIA Systems | Japan, private; Dasan Networks | South Korea, listed'),
 'n26_cabling_us': (9, 'Corning | US, listed; CommScope (reported renamed Vistance Networks, owner of Ruckus Networks: confirm) | US, listed; Belden | US, listed; Amphenol | US, listed; Panduit | US, private; Leviton | US, private; Siemon | US, private'),
 'n27_cabling_europe': (9, 'Prysmian | Italy, listed; Legrand | France, listed; Nexans | France, listed; Huber+Suhner | Switzerland, listed; Reichle & De-Massari (R&M) | Switzerland, private; Rosenberger | Germany, private; AFL | US, subsidiary of Fujikura'),
 'n28_distribution': (11, 'World Wide Technology | US, private; Westcon-Comstor | subsidiary of Datatec; Exclusive Networks | France (reported taken private in 2025: confirm); Infinigate | Switzerland, private equity; Presidio | US, private equity; Logicalis | UK, subsidiary of Datatec; ScanSource | US, listed'),
 'n29_regional': (0, 'VVDN Technologies | India, private; ITI Limited | India, listed, state-owned; Intelbras | Brazil, listed; Datacom | Brazil, private; Netaş | Turkey, listed; Allot | Israel, listed; Ubiquoss | South Korea, listed'),
 'n30_makers': (12, 'Foxconn Industrial Internet (FII) | China, listed; Fabrinet | Thailand, listed; Jabil | US, listed; Celestica | Canada, listed; Quanta Cloud Technology (QCT) | Taiwan, subsidiary of Quanta Computer; Edgecore Networks | Taiwan, subsidiary of Accton; Technetix | UK, private'),
 'n31_voice_europe': (0, 'Mitel | Canada, private; Avaya | US, private; AudioCodes | Israel, listed; Sangoma Technologies | Canada, listed; Infovista | France, private equity; Teldat | Spain, private; Net Insight | Sweden, listed'),
 # third wave, added 13:50 UTC: names the first list missed (distribution, IoT silicon and connectivity, industrial connectivity, Asia)
 'n32_more_dist': (11, 'Wesco International (Anixter) | US, listed; Netceed | private; Graybar | US, employee-owned; Hughes Network Systems (EchoStar) | US, subsidiary of EchoStar; Belkin | US, subsidiary of Foxconn Interconnect Technology; Open Systems | Switzerland, private; Ezurio | US, private equity'),
 'n33_more_iot': (3, 'Semtech | US, listed; Espressif Systems | China, listed; Nordic Semiconductor | Norway, listed; Silicon Labs | US, listed (reported being bought by Texas Instruments: confirm); Aeris | US, private; emnify | Germany, private; KORE Wireless | US, listed'),
 'n34_more_industrial': (8, 'Kontron | Austria and Germany, listed; Weidmüller | Germany, private; Harting | Germany, private; LAPP | Germany, private; Skyworth Digital | China, listed; Venture Corporation | Singapore, listed; EFM Networks (ipTIME) | South Korea, listed'),
}
def parse(t):
    seg, names = T[t]
    out = []
    for x in names.split(';'):
        x = x.strip()
        if not x: continue
        n, _, h = x.partition('|')
        out.append({'name': n.strip(), 'hint': h.strip(), 'segment_default': SEGMENTS[seg]})
    return out
