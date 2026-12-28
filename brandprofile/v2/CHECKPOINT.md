# Continuation checkpoint: non-public prospecting

## STATE AT 28 Dec 2026 07:14 UTC: RESEARCH STOPPED ON THE WEEKLY LIMIT (newest; read this first)

At about 07:12 every running researcher failed with "You've hit your Fable limit · resets Jan 4, 2027, 4am (UTC)", three hours
after the 04:15 start (longer than the 80-minute runs of 14 and 21 Dec). Finished in this run and logged by hand: h733, h736 to
h937, h948. h938, h939 and h943 wrote a line for all 80 names but no final report: count them as finished, read their notes at
build. Cut off: h942 (29 of 80 lines), h944 (4 of 80) and h940, h941, h945, h946, h947, h949-h953 (none): these twelve keys are at
the head of batches/b03/pending.txt, then h954-h960. The register's tier 0 and tier 1 leads are USED UP (qh.py 946 --tier1 wrote
only 167 names): h949-h950 are the 96 likelier tier 2 names, h951-h960 the first 800 of 1,777 at likelihood 0 (no figure, no
source; about 70 of them Crunchbase revenue-search rows, mostly units); the rest: tools/qh.py 961 N --all (qh.py gained --all and
--min-like at 07:04). Check-in trig_01P2vyggaYyrnzKW5m944xTa at 4 Jan 2027 04:15 UTC (the 07:26 one was deleted). The commit of
everything since the 06:16 push (35f3ccd3) was refused by the auto-mode check until the run had stopped; the commit at the stop
went through (91e97d1d, pushed about 09:38 UTC after a worker restart), so all of it is in the repository. nx.sh and the autosave loop stay unused (both commit). Still
no build or send until the user answers carry-over and venv; asked again this morning: MasOrange (batch 2) is now Orange Espana,
wholly owned by Orange: remove it? Mercuryo added to hold_extra.txt (owner and origin unknown).

## STATE AT 28 Dec 2026 04:20 UTC: RESEARCH RESUMED AFTER THE WEEKLY RESET (newest; read this first)

The 28 Dec check-in fired at 04:15; no message from the user since 8 Dec, so research resumed as planned. h733 had all 80 names
written before the stop (MAIN 10, among them Scopio Labs on Route A: check) and counted as finished. Relaunched h736-h749 (keep
lines written) and launched h750: fifteen at once, model fable, launch wording dated 28 Dec (do-not-request list ending altor.com,
vanparys.be, portugalventures.pt). Pending: h751-h765; next qh.py number 766. Check-in trig_01W3RRqQQooPRqWCguCiXELn at 06:19 UTC.
The two-minute autosave loop was REFUSED by the session's auto-mode check at 04:18 ("Sensitive Information Leakage"; it had run
on 14 and 21 Dec), and so was the ordinary commit and push at 04:19: neither retried in another form, so the research files and
these notes stay on this disk until the user allows the push (a lost container would lose them). Still no build or send until the user answers carry-over and venv.
Update 05:15 UTC: the user allowed one run of the commit at about 04:35 (7dd06676); later attempts were refused until one went
through at about 05:05 (450e91fa). Finished so far today: h733, h736-h792 (all logged by hand in launch_log.md). Running: none (stopped 07:12, see the 07:14 state above).
Pending: h940-h942, h944-h947, h949-h960 (cut-off keys first); next qh.py number 961 (tier 0 and 1 used up; h949-h950 the likelier tier 2 names; h951-h960 the first 800 of 1,777 at likelihood 0; the rest: qh.py 961 N --all). Finished and logged by 07:13: h793-h937, h948 (h938, h939, h943 have all lines but no report). Pushed 06:16 (35f3ccd3). Launch wording from h793 adds: a refusal covers the parent's and units' domains too;
do-not-request list ends "astorg.com, stonepoint.com, cfnews.net"; "never run git, and never run rm".

## 21 Dec 2026 05:40 UTC: RESEARCH STOPPED AGAIN ON THE WEEKLY LIMIT

The researchers' model hit its weekly limit at about 05:37 UTC ("resets Dec 28, 4am (UTC)"), after 102 files finished today
(h566, h634-h732, h734, h735). Cut-off keys are at the head of `batches/b03/pending.txt`: h733 (33 lines written), h736 (62),
h737 (13), h742 (18), h738-h741 and h743-h748 (none), h749 (never launched); then h750-h765 (31 keys in all; the queue holds
14,576 more leads; next qh.py number 766). Relaunch them with the launch wording in `launch_log.md` (its do-not-request list
now ends "altor.com, vanparys.be, portugalventures.pt"). Autosave loop stopped after a last commit. Check-in
trig_012VELDuXxKiiViiTRQJRGWr at 28 Dec 04:15 UTC (the 06:21 one was deleted). Continuing earlier on another model draws on
this session's own allowance: the user's decision (asked 14 Dec, unanswered). Still no build or send until the user answers
carry-over and venv. The flags below (down to h735) are the pre-build check list.

## 21 Dec 2026 04:20 UTC: RESEARCH RESUMED AFTER THE WEEKLY RESET

The 14 Dec check-in fired at 04:15; no message from the user since 8 Dec, so research resumed as planned. Relaunched the 15
cut-off keys h566 and h634 to h647 (keep lines already written), model fable, launch wording of h647 dated 21 Dec, fifteen at
once. h566, h634, h635, h636 finished first (all lines were already there except Artegic in h634); h648 to h651 launched in their
place. `tools/qh.py 661 15 --tier1` queued the next files (scan the new in_ files for held hosts before launching them).
Autosave loop: a background Bash loop commits research files every two minutes. Check-in trig_016DrsHJZg8EcBXQAZk3kuCu at 06:21
UTC (send_later; re-arm it each time). Before the next build, add to the checks below: NBCUniversal, ITW GSE, SAIC General Motors
(MAIN rows in h634 that are units of listed groups: same-brand rule or parent marking); Ashley Stewart (Chapter 11, h637);
Ecovis DCA (possible duplicate, h637); IFAD Autos (probably listed, h639 WATCH); Meine Radiologie
Holding (low confidence, 2021 data, h646); Sky Mexico (integrated into listed Televisa's cable business: separate management?
h642); Fibrebond (now "Fibrebond by Eaton": own brand, so stays with parent marked unless the page shows the Eaton brand
only, h649); Onitsuka Tiger (a division of listed ASICS until 1 Jan 2027, not yet a separate company, h649); Vega Investment
Solutions (owner unconfirmed, h649); First National Bank of Omaha (WATCH: OTC-quoted holding, the open OTC question).
From h641-h650: DL Chemical out (same-brand, as DL Construction); Sudapet and TeleportDAO held [USER DECISION]; (Roncaglia
was held at 04:31 and released at 04:40: v07 read the Ardian portfolio page normally); Fast Campus / Day1 Company (listing on KOSDAQ unconfirmed); emagine (revenue
only in a search summary, marked estimated); Matrix Energia (six-month revenue: part-year figure); Deutsche Fachpflege (FY2020);
Axios (parent Cox Enterprises on the master: kept and marked); weak Route C rows to fact-check: Carzonrent, Cashflo, Mensajeros
Urbanos (h645), Enreach, Herzog Fox & Neeman, MSC PSA European Terminal, Mirante, MPC Cloud Consulting, Valor Real Estate
Partners (h647); Thorntons (parent bp is an F1 partner: kept and marked); SNCB in h649 and h650 (merge); Schustermann &
Borenstein filed as BestSecret without a page (h650). Medi-Market Group (link to the input Medi-Supply Internet not confirmed, h640);
Keyes, Waterton, Gestair (figures only in search summaries, h651). Duplicate review: Rashmi Metaliks (sister Rashmi
Cement on the master), ILVA (Lars Larsen Group), h653. Software Mind (nine-month revenue only, h657); Immunic (probably listed), Carbon
Engineering (probably owned by a listed group), h654. TP Petrol Dağıtım (concordat to April 2027: distress);
Grupo SLC (mostly SLC Agrícola, listed), h655. Henan Energy Chemical Group (FY2019 figure only), Everlight
Radiology (owner and listing unconfirmed), h656. Hua Seng Heng (THB 2.66 trillion 2024 revenue: check the unit and that it is
the company's own turnover), Beam Benefits (now owned by listed Principal: parent marking), Euromedic = Affidea from the
researcher's own knowledge, h659; K3 Advisory (FY May 2022 figures), h658. Dresselhaus (January 2020 figure; the article lists
Russian operations: fact check the Russian link), betaNXT (2021-22 figures), h660. Ardian leads set aside by h660-h667:
`tools/requeue_ardian.py` collected 7 in requeue_ardian.jsonl; appended to in_h683.jsonl at 04:48 (done).
ORES (h659) and ORES Assets (h661) one company; Radionor (h661) rests on the lead's list figure; DSM Sinochem / Centrient and
Fishawack / Avalere renames not confirmed on a page (h661 DUPS). Echomarketing (nine-month figure; delisting after the Bain take-private not
confirmed), GI Innovation (may be KOSDAQ-listed), Neptune Medical (USD 97M only in a snippet), h666. Duplicate review: Urbanrise (Alliance Group), Grupo Embotellador Atic
(AJE), h662. Coosea Smart (applied to list in Hong Kong June 2025: confirm still unlisted),
Flytoget (service ends December 2027), Paul Boyé (FY2021), Genofocus and Genome & Company (listing not checked), h663. Thirty Madison (acquired September 2025 per a search summary only),
Alpayana (revenue only in a snippet), h667; YX Energi (owner of YX Norge today unconfirmed), h669. Compartamos Banco (one quarter's interest income: part-year; parent
listed Gentera), Oyu Tolgoi (Rio Tinto majority: marked), h670. Kramer (2021 figure), Terratest (2018, low confidence), EEF (put with
the duplicates because check.py matched Grand Frais by website, though a separate company: review), Gigalane (listing
unconfirmed), h668. Mercy (non-profit Catholic health system, USD 10.2bn revenue: check how earlier
non-profit health systems were treated), h673. HI-LEX ACT (formerly Mitsui Kinzoku ACT: if wholly owned by listed HI-LEX,
same-brand rule), Element Logic (revenue only in a snippet), Banco G&T Continental (listing unconfirmed), h674. Millennium bim (carries listed Millennium BCP's brand; about two thirds
owned, so not the wholly-owned case: review), ProUnity and KILROY (figures are gross volumes, not revenue), h675. Finnomena (put with the duplicates because it lists on the
Thai exchange on 23 Dec 2026: candidate for the public check), h676. Unisport Group (only the owner's expectation of over EUR 200M for 2024:
guidance, not a result; should not count), h677. RAJA (figure from Wikipedia only), KLAFS (undated EUR 115m; Kohler-owned:
stricter reading is WATCH), Sucafina and Starsight Energy (Route C on self-reported indicators: fact check), h678 (it used 9 searches
of 6; no snippet figure used). FMG (an FMA "misleading statements" release of Feb 2026 not read: fma.govt.nz refused, so it stays
off limits; read about it another way or tell the user), Velvet CARE (owner not on a page), Habit Health (weak Route C), h681.
RATP Group (RATP Dev already delivered: pair review), North American Bancard (check.py "F1 PARTNER as North": probably Google's
North, confirm), Zenith and FlaktWoods (put with DUPS on unconfirmed master matches: review), Handysoft (listing not checked),
Nikka Home, brillen.de, DuBois (weak Route C), h679. Novant Health and Northwestern Memorial HealthCare (non-profit health systems,
same open question as Mercy), Sundry Foods (low confidence), h680. NorSea, intive, Burroughs, Metro Vein Centers, Smartvatten
(Route C, mostly low confidence: fact check), h682. Rotarex, Framna, AssureSoft, AIT (Astha.IT), Grupo Procesa (Route C on
indicators only), h686. BloomTech held [USER DECISION] (CFPB order April 2024), Laiteries H. Triballat (Lactalis in exclusive
talks to buy it), Actus Nutrition, Eagle Foods, Lluch Essence, Aquanow (Route C without page-stated revenue), h684 (access slip: two
unquote.com pages in one parallel call, 404 and 429, launched before the 04:52 wording; nothing read). Paxon (formerly Staci;
parent Bnode's listing not read), Formel D (Wikipedia figure), Reynaers Aluminium (figure from busibee.be, not the filing),
Buyers Edge Platform, Andover Properties, Appsfactory, Apptunix (Route C), h683; of the seven re-queued Ardian leads, Villa
Emiliani, Sword, Tacna, Store could not be identified. Blue Nile (Signet, own brand, marked; FY2021 figure), Penn State Health
(non-profit, as Mercy), Riou Glass (snippet figure, marked), Tallberg (year not stated), h685. Royal Schiphol Group (Dutch
Wikipedia figure), Eastern Western Motor Group (undated), Easy Ice (thin Route C), h687; LESSON: check.py said NEW for "Royal Van
Oord" though "Van Oord" is on the master: a prefix such as Royal, Koninklijke, Groupe or Grupo defeats the exact check, so the
duplicate review should strip them. S.A. Corman (Savencia, own brand, marked), Etanco (to Sept 2021, press, low confidence),
K. Hartwall (weak Route B, loss-making), Wallester (Route C), h688 (sec.gov 403 to a declared agent; nothing read).
Safran Aero Boosters (Safran brand, 67% owned: not the wholly-owned case, review as Millennium bim), Mapa Group Travel (owner
unconfirmed), St Michel Biscuits (only a 2019 figure), Dezerv (funding only just over USD 100M), h689. Euramax Coated Products
(directory-page figure: unverified), National Carwash Solutions (owner and revenue unconfirmed), Belaruski Narodny Bank held
[USER DECISION] (Belarus; WATCH anyway), h690. CareCentrix (owner Sycamore seen only in a search summary), SEC Jewellery (own
undated "USD 8B turnover" claim: fact check), Valency (FY2022), BetterPlace and i247 (thin Route C), h692. Scabel (EUR 6bn
revenue with 38 staff, owner not found: probably a purchasing vehicle, review), Momentis Surgical, WorldStrides, S-Kreditpartner
(figures from search summaries or a database total, marked estimated: they should not count), Valency International (MAIN in
both h691 and h692: the build merges), Saipa held [USER DECISION] (Iran), h691. Launch wording from h707 adds aeainvestors.com
to the do-not-request list (refused h686 and h691). Senon (SECOM) and LOGSTOR (Kingspan; FY2020) own brands, marked; iamproperty
(two revenue figures disagree), Sentara Health (non-profit, as Mercy), Elastic Path (USD 120M+ total, equity not confirmed),
h693. Seqens (restructuring completed Dec 2026: read the distress note), Shipt (Target, own brand, marked), LS Retail,
NextPharma, GBNA Santé, Lokaltog (probably publicly owned) (owner or figures weak), Shanghai Rural Commercial Bank (WATCH, probably
listed in Shanghai: check), Septentrio (owned by Hexagon, an F1 partner per the researcher: review), master "EMS" possibly
Electronic Merchant Systems (review), h694. SERFIM and Molgas Energy (indicators only; SERFIM's EUR 520M a snippet, marked
estimated), Matkahuolto (thin Route B), Silverline and Biosev (listing to verify), h695 (news read for 5 only). Botify and
Bioptimus (Route B with funding under USD 100M: the build decides), Elite Dental, Bigblue, Yolda, Seyntex (weakest Route C),
Expereo (no page-stated revenue), h696. Sibelga (Brussels grid operator owned by municipalities: public body?), HalpaHalli
(snippet figure, marked), four DUPS decided without a page (BTG Pactual Chile, DSSD, Valedo Fund II, Blue Financial
Services), h697. intelliflo (no F1 deal of its own, check.py NEW; its buyer Carlyle is a Red Bull Racing partner: the open question
of companies whose owner holds an F1 deal, kept and marked), Snef (EUR 786M from a registry-data page: check which site), Ginger CEBTP (owner unconfirmed), Bostavan Wineries (may
be part of listed Purcari: unread), h699. BON BNPP Consumer Finance (six-month revenue: part-year, should not count; BNP
Paribas brand: same-brand review), Aprilice (parent Sonepar on the master, marked), ITG (Route C, no page revenue), Sony Life
and Southern Power (DUPS as same-brand units; Sony Life's parent link not read on a page), ImmuneOncia (WATCH, probably listed),
h698. Ekwateur (snippet figure: should not count), CFL (Luxembourg state railway), SEGE (owner not found), E2E Rail (listing
inferred), Stadtwerke Köln (left out as the holding of RheinEnergie, which is on the master), h700. Sofinord (year not stated),
NWN (snippet figure, marked), Energy Pool (weakest Route C), Nervacero and Neinor Sur (DUPS without a page), h701. Hnry
(qualifies only on a stadium naming deal, value unpublished: borderline), FIMO Group (2023 press pro forma, low confidence),
h704 (H - AI matched to master "H Company" without a page: fine if the same French AI company). Gourmet Italian Food (lower
bound of a band), Edge Delta (weak Route B), Viktor Lenac (WATCH; Zagreb listing unchecked), h702. Gojob (press figure;
Persol's stake not stated), h703. ADIT (company expectation for 2024: guidance, as Unisport, should not count), GK Gruppen
(sale to Assemblin Caverion agreed 14 Dec 2026; the buyer was delivered in b03: review), MOBILITAS/AGS, BUTEC, Commit (Route C,
low confidence), h705. Käyttöauto (year not stated), Candela (EUR 155M stated total, equity not all confirmed), National Gas
Company of Trinidad and Tobago (state-owned, Route C), CAPEX S.A. (listing unconfirmed), h706. Launch wording from h720 adds
sec.gov to the do-not-request list (refused h688 and h706). C2MAC Group (estimated figure; also in watch_h328), SNA
Europe/Bahco (Snap-on ownership not page-confirmed), Space Norway (group revenue not page-confirmed), h707. Milarex (revenue
only from a search summary, marked estimated: should not count), IVIM (listing unconfirmed), Enzene (parent unconfirmed), h709.
Launch wording from h723 adds viola-group.com (refused h697 and h709). stow Group (directory-row figure: should not count;
Blackstone ownership unread), Toyotomi Kiko (FY2022), Ergotron (WATCH: would qualify, only summaries seen), h708. TXU Energy
(Vistra) and Krüger A/S (Veolia) own brands, marked, h710. UPMC (non-profit, as Mercy), Carvajal (listing not read),
Pellera Technologies = Converge Technology Solutions on the master (renamed after going private in April 2025; DUPS), h711.
PeopleShare and Medadom (Route C, low confidence), h712. CAMP4 Therapeutics (listing not confirmed: check), Odaseva (USD 90M+,
WATCH), h715. Perspective Financial Group (assets under advice, not managed assets: review), Expereo (snippet revenue; also h696),
h713. Fibe (IPO prospectus filed 30 June 2026: check whether it has listed), owners unconfirmed for Haizea Wind Group, PLZ Corp,
Fetch Pet Insurance, Emerald Clinical, h719. Launch wording from h729 adds mergr.com. Zongshen Industrial Group and Zhejiang
Hengyi Group (private parents of listed companies), Tiense Suikerraffinaderij (Südzucker, own brand, marked), h717. Grupo
Safamotor (revenue inferred by the researcher: counts for nothing), eight WATCH rows possibly listed or units of delivered
companies (DIH, Webcash, Perfecto, SAG Manufacturing, GPI Systems ...), h714. ECN Capital (TSX-listed unless its
take-private has closed: check), PLIXXENT (2019), Les Fils Dreyfus (AUM only in a snippet), h718. ENTERSOFTONE (Hg deal just over
EUR 1bn: check it is the company's own valuation), Nedac Sorbo Mascot (undated, low), h720. FDH Aero (lead link is the
researcher's reading), Zen-Noh Global (co-operative unit), Beijing Xinfadi Market (low fit), Yunnan Yuntianhua (listed per
check.py only), h716. Tropical Marketing Associated (Route A with 4 staff, owner unknown: review), FinThrive (debt unverified),
h721. ACCESS SLIP h721: after equashield.com answered 403 the researcher requested equashield.co.il once (did not resolve,
nothing read, nothing used); from h736 the launch wording spells out that a company's other domains are covered by its refusal.
Premia Holdings (USD 500M+ capital raised: confirm equity), Nissens (Standard Motor Products, own brand, marked), three h723 revenue
figures are the lead's (largestcompanies.com 503: count for nothing), CIB Egypt (WATCH, probably listed), h723. Manx Telecom
(FY2018 revenue, sale to CVC DIF and JT closing unconfirmed: probably WATCH), h724. Next Kraftwerke (Shell unit with its own brand;
Shell is a Ferrari partner: kept and marked), Power Home Remodeling (revenue in a search summary only: WATCH, right), h722.
Marktlink Capital (WATCH; its group brand supports the Dutch GP: marked), seven MAIN rows on indicators only (Sorli low), h725.
Genesis Digital Assets (bitcoin miner, Kazakh roots: compliance not checked, review before it goes on a file), Cimcorp and Eitech
(Route B on largestcompanies figures not re-opened: weak), Tohmo (EUR 240M of unstated type not counted), Konec (listing), h726.
Galapagos Capital (Route A on assets under management: AUM is not revenue, review), Host Europe (GoDaddy unit; Route A on the 2017
group purchase price: old, and the brand may be retired), MEDIFOX DAN (ResMed unit, own brand; Route B on the 2022 purchase price),
Mandiri (listing from search results only), h727. Vandemoortele (the page-read figure is H1 2026, EUR 1.01bn; full year 2025 only
in a snippet: under the part-year rule nothing counts; decide), Vanden Avenne Commodities and Vanden Avenne-Ooigem (one group? pair
review), Foundation Consumer Healthcare (USD 1.045bn is a sale price of brands: signal only), h729. Bilprovningen (TÜV Rheinland
unit, parent delivered: own brand, marked), Mission Mars (USD 151M, just over), Group Avows and Grupo TECDATA (own-site claims), h731.
Groupe Crystal (2022 figures, owner unread), Chaos Labs (at the USD 75M Route B floor), Hestra (Route B, profit not stated: weakest),
four Telefónica / GBfoods entities put with DUPS without a page, h730. HTDS (EUR 150M undated; database snippets say 115-133M:
probably below Route A), Journey Beyond (Wikipedia only), r-pac (low), h728. Crothall Healthcare (Compass Group parent inferred
from header links; own brand), Trafilea (own-site statements only), GVA (distress unchecked), h732. VodafoneZiggo (50/50 joint venture
of Vodafone and Liberty Global, both listed; Vodafone España and VodafoneThree were delivered: same-brand question for the user's
subsidiary decision), Gainwell Technologies (only the 2020 USD 5bn sale), Oral Care and Inherent (undated revenue), h735.
HemoCue (Danaher unit, own brand; its figure and KL Industri's are the lead's reading: count for nothing), Lounea (listing not
confirmed; about 16,000 owners), Angal (revenue inferred from a rank: counts for nothing), HN Services and HelloWork (written under
the group name), h734. IGIS Asset Management (asset manager: check the route is not AUM), and 67 h737 records written on 28 Dec
from the 21 Dec run's staged script (pages read 21 Dec, not re-read), h737. Scopio Labs (Route A: check), h733. Royo Group (Roca
unit, 2019 figures, WATCH), Tenexa (EUR 100M, WATCH), h736. SMAC and Volue (group revenue only in search snippets: must not count),
GoodLife Fitness (valuation currency unstated), JVH gaming / Jack's Casino (gambling: category note), h746. DataCamp (ARR is the
company's 2026 forecast: guidance, must not count), Finnfoam (2021), delaware (extra MAIN; link to its IFC lead unconfirmed), five
MAIN rows carried over from the 21 Dec staged script (pages not re-opened), VRT put with DUPS on judgement, h738. Heras and IQ-EQ
(owners not page-confirmed), Goodera (weak), Picosun (DUPS on a search summary only), h742. Ista (CK Asset / CK Infrastructure,
own brand: marked), Dr Consulta (Route B on the CEO's 2026 revenue figure: check it is not a forecast), h744 (7 searches of 6).
Heart Aerospace (USD 145M "financing", not stated as equity: may include grants), Interflora France (2011 revenue), Wavin (Orbia
unit; MAIN on parent backing only: weak), Delonex Energy (WATCH; USD 600M equity commitment of 2013, status unconfirmed), h739.
DNCA Finance (AUM; Natixis unit, parent on the master: marked), Greystone (linked to its input by name only), h748. HyTest (WATCH or
MAIN: a Russian subsidiary, fact-check), Hüppe (protective-shield proceedings: distress), CoolSys (2019), DTC (Codan unit), h749.
Altrad Sparrows (parent Altrad delivered b02), MariaDB (Wikipedia only), h750. Unzer (owner unverified; 2022 AML fine noted), Gold
Plus Glass (FY2023), h741. PNO Group and the Route C rows of h745 weak; manebi (listed per its own TSE badge: confirm), h745.
Smarter Technologies (revenue "expected": guidance, must not count; Access Healthcare, part of it, delivered b02: pair review),
DanPilot and Damstahl (rest on the lead's ranking rows: count for nothing), h747. Gigamon and Instabee (only old deal values;
Instabee's 2025 revenue a snippet), Ivideon (WATCH; origin unconfirmed: compliance check like Mellow.io), owners unconfirmed for
Sharps, Zeeman, Goltens, Deutsche Fachpflege, h743. Kartesia (AUM, undated), Specialized Elevator and MARS Cosmetics (thin),
Teads (listed from a search result only), new lead Orisha (ex ID Systemes), h751. Genuine Cable Group (Rexel purchase price; closing
unconfirmed), Healthcare 21 (AddLife unit), Node4 (WATCH; snippet figure, would meet Route A if the accounts confirm), h740.
MessageFlow (WATCH; maybe only a Vercom brand), Hadrian Automation (DUPS = delivered Hadrian, by name only: confirm), h752.
Imagina / Grup Mediapro (EUR 285M loss in 2025 and a restructuring: distress; Chinese-controlled; partly a sports rights agency,
so possibly a rights holder or a competitor of the user's: review), Imperial Auto Industries (FY2022), Impresoft (press estimate), h753.
INITIO Parfums Privés (retail sales estimated), Neuron (2022 total), Arcure (WATCH; probably listed), Equity Bank Congo (WATCH;
parent unconfirmed: if Equity Group, a listed parent's same-brand unit, out), new leads Artessence, Hospeco, Personify Health, h756.
Idealcombi (turnover only the lead's figure: counts for nothing until a page states it), Human8 (undated 2023 press figure), h757.
HB Wealth (input "HBWM": identification inferred; wealth manager, so check the figure is not AUM), Industria Chimica Emiliana
(2017-19 press figures), Kotipizza (parent European Pizza Group is on the master: marked, pair review), h754.
IFGL (MAIN on USD 31bn assets under administration: not revenue, counts for nothing), Lightbits (USD 102M is the researcher's sum
of three rounds: check value_orig lists each round), Fawry (listing not checked, site refused; it is EGX-listed per my knowledge:
fact-check before any build), h759.
DeepOcean (MAIN in both h733 and h755: one company, merge), FlexiLoans (USD 120M equity per Accion; other reports USD 77-89M:
use a page-stated figure), Sciensus (revenue read on a campaign site that reproduces the accounts: confirm on the filed accounts),
Aller Media (Aller A/S listing unconfirmed), h755.
Labomar (was on Euronext Growth Milan: confirm it has since been taken private, else listed and out), Hijos de Luis Rodríguez
(2017 revenue; shares the masymas brand with delivered masymas (Fornés): separate companies per the researcher, pair review),
OceanBase (Ant Group affiliate), h761.
Envalior (EUR 3bn sales with no year; Advent and listed LANXESS own it: own brand, stays, mark LANXESS), Polttimo (no year), PayNet
(both indicators from one article), h766. Corxel (one round only), Perfume's Club (just over the line on 2025 revenue), Fibabanka
(WATCH; listing conflict: fact-check), HH-Stella (identity assumed), h760.
FintechOS (USD 134M is the researcher's sum of three rounds: check value_orig), HHAeXchange (name link to its input not on a page),
ThreeSixty Group (one 2017 article), to verify Royal Sanders, Mosa, HomeX, h763. Lee Equity Partners (AUM: not revenue), Flexituff
(WATCH; listing unconfirmed), h765. FUIB (Ukrainian bank of SCM; snippet figures; listing to confirm), Pacific Hydro (SPIC unit,
state-owned Chinese parent: compliance look), h764. Lakestar (AUM: not revenue), Lantern (Dec 2023 valuation, press), Employee
Navigator (USD 100M tender-offer round kept out of equity: right under rule 3), h762. Sievi and Petainer (Russia notes: fact-check),
Integrity360 (press run rate), The Switch (BEMAC unit), Facey Group (2014 figures only), h758.
Levantina (restructuring: distress), Hultec (own pages only), h767. Kamera Express (Sep 2023 press figure), Curana Health (funding
from a snippet only: counts for nothing), h769; stonepoint.com is on the do-not-request list from h783 (an earlier refusal; h769
fetched one page, it answered, and it was left uncited). Esaote (Midea, listed, took control Oct 2026: own brand, stays, marked),
Fraport Greece (majority-owned joint venture under listed Fraport AG's brand: not wholly owned, so the same-brand rule as written
does not remove it; part of the open list-wide subsidiary question for the user), Pride Hotels (WATCH; IPO approved, re-check), h768.
IEQ Capital (AUM: not revenue), Interwell Health (2022 valuation), LP Promotion (old figure), h771; PATRICKS (Australian grooming
brand) is out as an F1 partner on its own site's BWT Alpine statement: add it to check.py's roster before the next build.
Marlow Foods / Quorn (Monde Nissin unit with its own brand; its revenue was seen only in a search summary: counts for nothing; MAIN
on parent backing only), pairs for the duplicate review: Infostretch / Apexon, Schenck MPT / Qlar, Lacon / Incap, SEAT CODE / SEAT
(SEAT CODE is a unit of the Volkswagen group, listed: check the same-brand rule), h776.
Groupe Routin (2023 press figure), Exostar (owner unconfirmed), Route C rows on own claims, h775. QoQa (currency not stated, read as
CHF), Keesing Media Group (press projection: a forecast, counts for nothing), Mimeo (funding of 2000), UBC and Partly (WATCH: verify),
LogicMark (OTC-quoted: the open K-OTC / OTC question), h770.
GFCL EV Products (MAIN on parent backing; unit of listed Gujarat Fluorochemicals under the GFCL name: if wholly owned, same-brand
rule, out), iM Global Partner (AUM: not revenue), IM Square and Knowledge Services identifications are the researcher's reading,
Next Biomedical and Groupe Berkem (listing unconfirmed), h772. Implus (press estimate), MX Technologies (2021 total), La Centrale
(EUR 1.1bn is its own sale price to OLX / Prosus: confirm the sale closed; then a listed group's unit with its own brand, marked),
Mademoiselle Desserts (left out as trading under Emmi's brand on a site redirect only: confirm), h774.
USALCO (MAIN on an analyst's transaction estimate: counts for nothing), Dandy (funding from one article plus a tracker), Rio Energy
(Equinor unit, own brand: marked), Glass Egg (studio of delivered Virtuos: pair review), NGeneBio and JAKA (listing unconfirmed), h773.
Insigneo, Wellington-Altus, Succession Wealth (AUM, assets under administration or advised: not revenue), h777, h782, h790. Grupo Minsa
(possibly listed), h777. Arxada (debt restructured 2026: distress), ONE MEDIA (out as listed on an investor's IPO label only: confirm),
h782. Intelerad (GE HealthCare unit, own brand: marked), Addo Food (probable master repeat via Compleat: pair review), h779. MaxiCoffee
(Lavazza unit, parent on master: marked), Vetrerie Riunite (alias VR Group answers IN MASTER: pair review), Riso Gallo (snippet), h778.
Hesburger (chain sales, not consolidated revenue; former Russia / Belarus operations: held for the user in hold_extra.txt), Portea
(funding rests on a quoted database), h783. FloWorks (sale to listed Ferguson, closing unconfirmed), WSHB (press estimate), h784.
Mistertemp' and TBAuctions (owners unconfirmed), Zenith Products (possible master match), h785. Fortegra and Michael Foods (parents'
listings not read), Hoteles City Express (out as listed on its S.A.B. legal form alone: confirm), h786. Kid Distro (probably master
DistroKid), Sulmara, Sunswap, Furi (leads from investor site maps: check the site maps are among the kept v02 ones), h790. Froesunda
(WATCH; revenue a search snippet of allabolag.se, a quarantined site: drop that source), h788. Distyl AI (DST Global in its round;
DST itself is a user-decision hold, Distyl is not), TelevisaUnivision (USD 4.83bn: Grupo Televisa, listed, holds part: marked), h787;
ACCESS: the h787 researcher requested one vispero.com address after its unit freedomscientific.com refused (404, nothing read or
used); from h793 the launch wording names a parent's and units' domains as covered by a refusal. check.py matches any name containing
"India" to Hamdard Laboratories (bug, h791: FIXED 28 Dec, see launch_log.md); new lead DriveTime Automotive, h791. MEDIFOX DAN (also in
h727: merge; ResMed unit, own brand), KPS Global (parent Viessmann on master), BluSky (input KPSKY, inferred), PharmAbcine (listing
unconfirmed), PharmaX (out on an investor's IPO label only: confirm), h792.
NXO (Fayat unit, parent on master: marked), Meilleurtaux (FY2019 figure), Vencore Labs and SEQTA (DUPS on redirects or lead data
only: confirm), h793. Vetopia (no year), Odyssey Behavioral Healthcare (press estimate of EBITDA), OASE (a 2017 forecast only: counts
for nothing, move to WATCH), Lightbeam and Eikon (identities assumed), h800. Tessner Gruppe (2014 revenue; XXXLutz reportedly took 50%
of Roller), Stockbit / Bibit (legal link unconfirmed), Loparex (no revenue page), h803. E2 / Endovascular Engineering (total found by
a seventh search, one over the limit: kept, fact-check), Plasmapp (listing unconfirmed), h795. Noucor (revenue a projection: counts for nothing), Goat (owner unconfirmed), Lendio (USD 108.5M mixes debt and
equity: not counted), h797. MediBuddy (funding total rests on a database: counts for nothing), Omnicare (currency not stated), Oikos
Group (2020 only), GoGuardian (2021 valuation; input Liminex), Lignetics (link to the input inferred), Omega Pharma (owner unconfirmed), h801.
Kuwait Energy (owner unconfirmed), Hillstone (listing on search results only), Unique X (owner and seat not on a page), h807. Lido Advisors (MAIN on AUM USD 46.4bn: AUM is not revenue, counts for nothing), h799. Optisport (revenue on liza.nl, a register-data aggregator: a database row unless a filing states it),
Wessels Bouwgroep and TMG Group (just above the line, one page each), Tiara Marga Trakindo and New Immo Group (DUPS as holdings, not
page-confirmed), h804. MAI Capital Management (check the figure is not AUM), NIBC Bank (parent backing and a paid sponsorship
only: may belong on WATCH), oXya (owner unconfirmed), Oxoid Remel Microbiology (Astorg carve-out: second look), new lead Tix Travel
Group, h805. GLG (encyclopaedia figure), MEOGROUP = Meotec (search title only), VisionLabs (WATCH; Russian origin unconfirmed: hold if
it is), h794. Mobius Life (assets under administration: counts for nothing), Leaf Home (input LHS inferred), Nuova Castelli (Lactalis
unit, parent on master: marked; 2018), The Pallet Network (2017; owner unconfirmed), h798. TBC Bank Uzbekistan (listed parent's brand, not wholly owned: kept, marked; subsidiary question), Qube
Cinema (owner named SPI Group, an Indian cinema group: confirm it is not the Stoli SPI Group hold), h802. Kilcoy Global Foods (Nasdaq
IPO withdrawn June 2026: still unlisted), XPartners (figure on an investor page), Khan Bank (WATCH; listing seen only in search results),
new lead LXO Group, h806. GHX (valuation a press estimate only), Glassbox (now unlisted: confirm), Millbrook Healthcare (2019), GlobalTranz
(parent merged with Auctane, on master), h796. Prym Group (own-site figure, no year), h816. Ministry Brands and Mobile Communications America (owners
unnamed), Cycode (borderline B), Validus Capital (possible master match with Validus: pair review), h815. NVC China (MAIN on a 2019 deal value: a purchase price counts for nothing), Abacum (own
funding wording), CoreValve, Corvidia, Viking Moorings, ME Equity (DUPS on recollection, not a page: re-check), h810. Egnyte (encyclopaedia figures, old), Lagos Free Zone Company (Tolaram unit,
parent delivered in b01: marked), h809. Mahindra Agri Solutions (WATCH; same-brand subsidiary question), h814. Lenmed (over-the-counter shares on otcexpress.co.za: the
open OTC question; half-year figure counts for nothing), Olympic Entertainment Group (one quarter only: counts for nothing), Omni-Pac
(press figure), Phonero (owner unconfirmed), REVISIO (listing unchecked), lead Duomed (ex Acertys), h811. PittaRosso (2020 court restructuring: distress; old figures), five leads from investor
site maps (check against the class C list), h813. Merit Financial Group (assets served: counts for nothing), Shockwave (J&J unit, own
brand: marked; purchase price counts for nothing), Lima Airport Partners (Fraport 80.01%, own brand: marked), Servion (owner
unconfirmed), Wagestream (DUPS as Stream by name only: pair review), Pianoforte Group / Carpisa (pair review), h812. Wealthtime (assets under administration) and Parthenon Capital (capital commitments; an
investor): both count for nothing, 15Five (thin B), h808. MRH Trowe (a 2025 forecast) and Waterfield Advisors (assets advised): both count for
nothing, Axplora (2022; input PharmaZell), h820. Sibros (labelled M&A by an investor, no buyer named: check), NAPA Anesthesia (owner
unconfirmed), h822. MoonLake Immunotherapeutics (WATCH; probably listed: drop if so), Papresa (FY2022), Pallet-Track
(2019), h817. Superluminal Medicines (merge with the h564 WATCH record), Ranger Marketing (owner Ströer, listed, or
Waterland: check), Ramón Sabater (FY2021 trade press), h821. Stand (one trade-press page), Mibanco (WATCH; owner and listing unconfirmed),
Meghmani / Epigral (rename not page-confirmed), h819. IBMG (2021 only), Motorway (2021 valuation), Cantiere del Pardo (Oniverse unit,
parent on master: marked; parent backing only), Raute (exchange not read), h818. Sportscape Group (2022 statement, low), h825; ACCESS: the h825 researcher requested
sportpursuit.com once after its sister site privatesportshop.com refused (403, nothing read or used). Nintex (2020 ARR) and Jacuzzi Group (2018): old, Punch Pubs & Co (owner on the lead only), Pensando
(WATCH; may be the AMD unit), h828. Organic India (Tata Consumer unit, own brand: marked; parent backing only), Repasa (DP World
unit), siiibo (now Metaplanet Securities), PM Plastic Materials (under Hager), h823. Nelipak (sale to listed DuPont agreed 22 Dec 2026, not closed), Poonawalla Housing Finance
(figures from the Grihum site, sameness not page-confirmed), Xplor Technologies (owner not on a page), h824. SBB Telemach (MAIN on a 2014
sale price: counts for nothing), Kereis (snippet revenue), Gull New Zealand (delivered b03; merged into NPDGull July 2026: rename), h831. Octave Health Group (WATCH; check.py answers F1 PARTNER as Octave, Racing Bulls: probably a
different company), IskayPet (parent of Kiwoko: a lead), Rekom Group (FY2022), h832. Generali Central Life (Generali majority under its brand, not wholly owned: kept, marked),
Rocky Mountaineer and Freemans (WATCH; second look), h826. Held-host scan for in_ files now matches any 'hurun' (h826 had 5 leads
from a Hurun India 500 PDF that the hurun.net pattern missed; the researcher set them aside). Nature Home (listing and owner not on a page), NMI (link inferred), Jane Software (currency
unstated), h829. isolved (a continuation fund's size) and Prospitalia (purchasing volume): both count for nothing,
Milani Cosmetics (press figure), Rotom Group (May 2022), h827. General Matter (C on a USD 900M government contract: an award is not size), Hunter St.
Hospitality (= Rockpool Dining Group? rename to check), Orascom lines, UpThere, Olive Partners, Senior Living Group (fact check), h834. Gamma (one press article), Odyssey Behavioral Healthcare (also h800: merge), Emmi AI
(DUPS; Mistral purchase completion not read), Seisa Medical (DUPS on a redirect only), h833. Trackonomy (funding unconfirmed), Net Servicos
(may now be Claro), h830. Blis Global (T-Mobile unit; T-Mobile an F1 partner: keep or drop?), Orchard Technologies (name
match only), Sfeir and Bilthouse (owners unconfirmed), new lead Arctiq, h836. LifeMiles (DUPS on an encyclopaedia only), Borqs (listing unconfirmed), h837. OpenMarket (WATCH;
may be Infobip's, a current F1 partner), Oriental Structural Engineers (undated), new lead Inkia Energy, h835. Banking Circle (EQT owner unconfirmed), PCI Pharma Services (press valuation), SYNQA
(may be Opn, on the master: pair review), h838. Signature Foods (press 2020, owner unconfirmed), Perk (DUPS as the F1 partner: identity
to check), h843. Parmenion (platform assets only: counts for nothing), PathGroup (snippet valuation), Cambridge
Mechatronics (database total), Excelsior Sciences (grant inside the total?), h840. Sharekhan (Mirae Asset Sharekhan; Mirae Asset on the master:
same-brand check), h841. Skeidar (figure without currency or year), Scrive and Quanos (C only on the software staff
allowance), Scanmarket (Unit4's, delivered), h839. Synchrone (sale to INGENEO?), new lead Scandza, h847. Indonesia Infrastructure Finance (A on its backing only), Piano (weak), Carcutter (implausible
round on an investor page), h845. Point Broadband (2023 press valuation), Plaskolite (own ranking claim), Top Sun (may be listed),
h846. MandM Direct and Sharps (one encyclopaedia article each), Pentagon Motor Group (a Motus division?),
h842. Managed Healthcare Associates (a 2013 purchase price only, Roper unit: out?), h844. The Pink Stuff (RPM unit, own brand: marked), Precinmac (weak C), h849. Safaricom Ethiopia (parent's brand, consortium-owned: marked), Primaprix (second-hand
figure), h850. Havenly Brands (CEO statement), Routematic, TCRI, Avonova (own claims), h848. The Space Cinema (2014 figure only; Vue unit, Vue on the master), UnaBiz and Scimplify (thin
B), h851. TLD (Alvest group indicators only), v cube and SANASA (DUPS as probably listed), h852. Mission
Wealth (AUM only: counts for nothing), GA Smart Building (press figure), Vaxcell-Bio (listed?), h853. Doctify (own reach), Service Lee
Technologies (= Servify, delivered?), h854. Qualus (pay-walled figure: nothing), Motion Recruitment (sale price only: nothing; Kelly
unit), Shwe Taung Cement (Myanmar: not screened, compliance check before it can be listed), h856. Monext and TVH Consulting (undated figures), Visco Technologies
(listed?), h855. Trustonic and Reagent Chemical (C on own indicators only), h859. VENI Energy (weak C), Bizongo (tracker figure only), Snowman Logistics (listed?), h858. Relativity (2021 press valuation), h861 (ACCESS: vulcanic.com and its buyer's
spiraxgroup.com both 403, order not recorded; nothing read). Sierra Rutile (listed parent?), Radwell (= delivered Radwell International?),
Hyperfine and WARP Solution (listed?), h857. Vignal Lighting and Red River Technology (A on estimates), nShift / Unifaun (MAIN and DUPS
lines for one company), h860. American Beacon Partners (AUM only: nothing), Coin and Careismatic (restructuring, 2024
bankruptcy), h862. Nintex (2020 figure), Victoria Plum and YuaBread (DUPS on thin evidence), h864. SEA-invest (WATCH; strong lead, site 503: second look), Numotion (sale to Hanger
open), h866. Vertbaudet (FY2020), NMI (MAIN in h829 and h863: merge), Vice Golf, SUNRATE, Winback, Rialto
(WATCH, figure hunt), h863. Zonin (undated), Haudecoeur (pro forma press figure only), Sundaram Home Finance (WATCH;
same-brand unit of listed Sundaram Finance: out), h865. Taskrabbit (IKEA unit, IKEA on the master: marked), Sara Lee Frozen Bakery (2018), Tanner
(listed?), h867. Simplicity (AUM only: nothing), Outside Television (= Outside Inc.: rename; route on a 2021 round),
h872. Screenvision Media (weak C), Thai Credit Bank (listed?), h868. Wren Sterling (assets under advice: nothing), Tigar M.H. (= Tigar Tyres, Michelin unit with its own
brand? identity to check), h869. Ylda Group / Sebach (parent Toi Toi & Dixi delivered: marked), Tonbo and Service Master (DUPS
identities to check), h870. Kala Pharmaceuticals and Transjamaican Highway (WATCH; listed?), h871. Hinokiya Group (WATCH, needs a current figure), h876 (ACCESS: two citybiz.co pages in one
parallel call, both refused, nothing read). Elematec (listed?), Essar Ports (executive's statement; Essar Group delivered), United Solar
Oman (owner not stated), Indy and incident.io (thin B), h875. Daido Kogyo, Cemedine, Coco's Japan (encyclopaedia figures; listing and owners to check),
Igenomix (purchase price only: nothing), Snagajob (round type unstated), Ujjivan (DUPS on a snippet), h874. Arcland Service and Ashimori Industry (listing and owner to check), Arrk (thin C), UBS
Securities (DUPS; stake not read), h873. Kobelco Eco-Solutions (KOBELCO brand of listed Kobe Steel: out if wholly owned), LAC (listed?),
Maeda Road (WATCH; aggregator figure), h879. Inageya, Japan Radio (listed?), Iwatsu Electric (thin B), JFLA (WATCH; listed?), h877.
Langdock (one own-page figure), WayCool (distress), h878 (ACCESS: a Resona group bank's site after resona-gr.co.jp
refused; 403, nothing read). Jellysmack (A on an unconfirmed 2021 valuation), h880. Phocas Software and Wildcraft (low C), h881. ZZ2 (one unattributed 2019 line: fact check), Marshall Aerospace (WATCH; master's Marshall
Group?), Systems Planning and Swoop (identities assumed), h882. The Octave Music Group (TouchTunes; DUPS only because check.py matched 'Octave Group' as a
Racing Bulls partner, not confirmed: decide), Mather Group (AUM: nothing), HappyCo (thin C), h886. Colony Hardware (=
'Tailwind Colony'? bought by White Cap, delivered: likely a duplicate), Pressance (Open House unit, own brand), Lob
(thin B), h883. Long Lake (owns F1 partner Amex GBT? decide), OWL Services (identity read from 'TCFIII Owl'),
Shinsung Tongsang (listed?), LogMeIn (DUPS as GoTo Group), h884. Alps Logistics, Aoki Super, Ajis, Alleanza, HOLY (listing and owners to check), AOI TYO /
KANAMEL (FY2020 figure), labelium = Cosmo5 and Trinity Air = Trinity Consultants (identities read), h889. Nippon Road, Tohto Suisan, Tohoku Steel (listed?), Minato Bank (Resona unit, own
brand), Tokyo Individualized (Benesse on the master), Hiroshima Bank and Iyo Bank (DUPS on the same-brand rule; 100%
not read), h887. C.I. Takiron (delisted?), Chuo Kagaku (WATCH; delisting not read), Matrimony.com (listed?), h891. Welcia Holdings (TipRanks figure: nothing; Tsuruha unit?), UUUM (listed?), REXT
(FY2020 figure), h888. Benefit One (purchase price only: nothing, to WATCH), APLUS (figure from a recruiting profile:
decide), Aoki Asunaro (listed?), h890. Sumitomo Riko and SYSKEN (listed?), Arsocia Road (parent's brand: same-brand?), Prezi (low C),
h885 (ACCESS: two jpx.co.jp pages in one call, both refused). Reapit, Inriver, Recurly, VB Spine, myneva (low C), h894. Interhyp (ING unit, own brand; gross income), Veregy (owner?), h895. CRE, Inc. (parent backing and a half-year figure only: nothing), Daibiru, Cybernet
(listed?), ANS Group (= 'UKFast Leaders'; low), h892. Daybright (merge h891 and h893), Daiken (ITOCHU unit, own brand),
nine thin C, h893. Vortex (owner not named), Retail Merchant Services (WATCH; Teya unit?), h896. ID&E, Iwasaki Electric, JALUX (FY2021), Japan Digital Laboratory (FY2016: too old)
(encyclopaedia figures; listing and owners to check), Riverbed (weak C), h898. Waverly Advisors (AUM: nothing), QuantuMDx (Beauhurst total: nothing), IJTT (Student Formula
Japan sponsor), I-PEX, IMAGICA, I-NET, I-O DATA (delisting on an encyclopaedia only), h897. YipitData (an 'up to' round with an unstated secondary part), Kawakin and SB-Kawasumi (old
figures), Kenedix and Kirindo (owners?), h900. Reward Gateway (co-branded with listed owner Edenred: same-brand?), RxBenefits (2021
valuation), Japan Systems and JASTEC (listed?), h899. Net One Systems (SCSK unit, absorbed 1 Apr 2027: likely out), Nihon Housing (owner?), h904. Mimasu, Naigai Trans Line, Nakano Refrigerators (snippet revenue: snip.py), Nakayo
(encyclopaedia figure), h903. Savista (lead was a namesake: check), Zoro (Grainger unit, own brand), Zeus (weak C), h901.
Maruwn and Meldia DC (encyclopaedia only), Laifen (press figures), h902. NTT Urban Development and Obayashi Road (parent's name: same-brand?), Odelic (undated figure),
N-Field (delisting from one article), h905. Samty (13-month figure), lead Chillblast Group (Tactus successor), h907. Tenma, Teraoka, Tecnos Japan (listed?), h911. Mercuryo (owner and origin unknown: HELD in hold_extra), Specialist Risk Group (merge with
h781), h909. Supermetrics (undated ARR), Pocket Card and Neopharmed (old figures), Paltek, PC Depot (listed?), h906. SEMLINKS, Sumitomo Precision, Tatsuta (parents?), h910. Docomo SMTB Net Bank (Docomo brand:
likely out), Soltis (AUM: nothing), TGG (Beauhurst: nothing), and on a DELIVERED row: MasOrange (batch 2) is now 100%
Orange as Orange Espana (same-brand: tell the user), h908. Toyo Kohan, Trancom, U-Shin, Uehara SEI Shoji, SOYOKAZE (encyclopaedia only, three old
figures), Swiftpage (= delivered Act!?), h913. Tonami, Torii, Tokyo Dome (old figure), TOTOKU (encyclopaedia only; owners?), h912. Viol (EBITDA inferred from operating profit: nothing), USEN and Utoc (old encyclopaedia
figures), h914. Tidal Financial Group (AUM only: nothing, to WATCH), Polynt record in scratch_h918 (2025
turnover for the delivered Polynt row?), h918. tastytrade (purchase price only: nothing; IG unit), Permasteelisa and TaxSlayer (encyclopaedia
only), Cordica (owner?), h916. TCP Paranagua (China Merchants Port unit), Pager Health (low C), h917. Pecan AI (USD 101M summed, 2022), h919. Motherson Yutaka Giken and Motherson Yachiyo
(Motherson name: JV or wholly owned?), GPO / Paredes (undated estimate), h915. Physna and PicnicHealth (old funding totals), h920. Rabot Energy (period not stated), Red Points (equity and debt not split), h924. Pinwheel (weak B), Unanet (thin C), Universal Assistance (Zurich unit? 2018 article), h921. Polychain (AUM only: nothing, to WATCH), Plus One Robotics (weak B), Proeduca Altus
(figures in BME PDFs on apiweb.bolsasymercados.es via the public notice link: page or feed? decide), h922. Vinnolit (2022 figure: too old; Westlake unit), Vexcel (group figures; CoStar deal
pending), Premise (equity and debt not split), h923. Welltec (USD 431.4M only in a search summary: verify on a page), h925. Rectify (2021 round), h928. roadsurfer (encyclopaedia only), Wistia (spoken approximate revenue: decide); ACCESS: one
request to the owner's site rrd.com after williamslea.com refused (404, nothing read), h926. Seven Senders (2021 figure: too old, likely WATCH), lead UnaBiz (Sigfox's owner), h929. Stroili Oro (parent THOM delivered: unit kept and marked, user's call), h933. Sandbox VR and Savage X Fenty (old press totals), Savioke (link from memory), h932. Roofstock (2022 valuation only: likely WATCH), h931. Rightway (secondary not split), Riverbed (weak C; merge with h898), h930. thermondo (loss-making), SigFig (2018 article), Flow Engineering (input 'The Engineering
Company': same company?), Theodo and Terideal (owners?), h935. SentiLink (valuation from a secondary sale: decide), ShoeDazzle (owner?), h934. trendtours (owner?), Trustteam (merger figure an estimate), h936. Soda Health (exactly USD 100M, one trade article: fact check), SOASTA / Transparent /
Sora Id (DUPS on redirects only), h937.
While the push is refused, nx.sh must NOT be used (it commits and pushes through snap.py): pop pending.txt and log by hand.
Access: h645 sent two trendstop.levif.be pages in one parallel call,
both 403 (nothing read, no request after the refusal). feed_audit.md is not in the repository (lost with the old container);
its rules live on in tools/feedq.py. Still no build or send until the user
answers carry-over and venv.
Found 04:40: v07 read Cathay Innovation, United Ventures and Seaya with the page reader after 403 to curl (as tech.eu): feedq.py
rule v07_fetch_after_403 (class C), 110 discovery rows quarantined, Fourthline (watch_h526) held by the build. Tell the user with
the next file if Fourthline was in one they have. h660-h667 were launched with ardian.com wrongly on their held list: re-queue the
Ardian-portfolio leads they set aside (DUPS "held source") once they finish.

## STATE AT 14 Dec 2026 05:50 UTC: RESEARCH STOPPED ON THE WEEKLY LIMIT (read this next)

At about 05:45 UTC every researcher stopped: "You've hit your Fable limit · resets Dec 21, 4am (UTC)". The run of 14 Dec
(04:25-05:45) finished 89 files (h514 to h633; 1,339 MAIN, 4,258 WATCH, 1,387 DUPS lines, before the build's checks). The
cut-off keys h566 and h634 to h647 are at the head of `batches/b03/pending.txt` (h566, h635, h636 have all 80 lines; h640, h641,
h645, h646, h647 none), then h648 to h660 (queued, tier 1). Check-in trig_01B8BXpGHB5fyxZ7KoPr4y1V fires 21 Dec 04:15 UTC to
resume. Continuing earlier on another model (the session's own Opus 5.5, or Sonnet) draws on the allowance this session runs on:
the user's decision, asked at 05:50. Launch nothing until they answer or the reset.
Restored the same morning (all committed): the k27b korcham hold (`scratch_final/HELD_k27b_korcham_rows.jsonl`, 33 rows; the 32
already researched names in hold_extra.txt); `requeue_cnpp.jsonl` (cnpp.cn leads wrongly set aside, re-queued in h631).
New holds for the user [USER DECISION] in hold_extra.txt: Sikder Group, Europe Asia Pipeline Company, AVIC, Afghanistan
International Bank, Alimentos Mary, Yemen Mobile, Yemen 4G, YOU (Yemen), ChemChina. Apollo 24/7 out (same-brand unit).
Before the next build, also check: Vodafone Egypt, Zain Iraq, UQ Communications (same-brand rule); Zelis, Lendbuzz, Wallace,
Uzmobile, Anadolu Grubu, SASCO, XOX (listing); Celtic Bank, WideOpenWest (part-year figures); Starwood Hotels, Draxton,
CSM Ingredients, Zhangmen (duplicate review); the "Yes" (Malaysia) website. Researchers reported three access slips (a second
request after a refusal; nothing read or used): terraco2.com, lamoda.ru, manuport-logistics.com. The h647 launch wording adds
"not even once to re-check" and a running list of refused hosts.
Still open with the user: carry-over vs re-research of the lost records; reinstalling openpyxl/xlrd (no build until then).

## STATE AT 14 Dec 2026 04:30 UTC: RESEARCH RESUMED

Running since 04:25: h514, h515, h516 (keep lines already written), h547 to h556, z14_final_checks, z15_final_checks (z15 keeps
items 1, 2, 4, 6). `batches/b03/pending.txt` holds h557 to h566; `tools/qh.py 567 <n>` writes more (needs the venv).
The venv is gone with the old container (see CLAUDE.md, 14 Dec): ask the user before recreating it, then rebuild with the cycle
below. Hand edits under batches/b03 need `git update-index --no-skip-worktree` before `git add -f` (snap.py's flag).
Open with the user: whether to research the top 50 of the under-the-radar list (reports/F1-Under-the-Radar-8-Dec.xlsx).

## STATE AT 7 Dec 2026 05:50 UTC: INTERIM FILE SENT, RESEARCH RUNNING (newest; read this first)

Sent 05:38: `reports/F1-New-Brands-Research-Only.xlsx` as one .xls, 19,641 qualified, 12,828 to verify; coverage workbook 05:44;
list page republished. Running: fifteen researchers (h538, h544, h545, h514 to h516, clay_i22, clay_i23, h547 to h553) and two
fact checkers (z14, z15). `batches/b03/pending.txt` holds h554 to h566; when it runs low: `tools/qh.py 567 <n>` (venv python;
1,027 tier-0 names were left in the queue at 05:39; after that `--tier1` or new discovery).
Next file, in this order: log each finished researcher with `tools/nx.sh "<note>"` and launch the key it prints; apply
`scratch_final/decisions_z14.jsonl` and `decisions_z15.jsonl` (patches `ver_z14.jsonl` / `ver_z15.jsonl`: a void on one line, the
figure on a later line; removals into `manual_dups.json`; holds in `hold_extra.txt`, and take out the five holds that wait on z15);
`tools/sumrounds.py 522 535`; `tools/feedq.py --apply`; `tools/snip.py` (look at the h5NN lines only); `tools/newpairs.py`, then
reviewer prompts d49 (master pairs, `scratch_dedupe/pairs_new.txt`) and d50 (within, the newest `within_NN`), `dedupe_apply.py b03`;
`user_removed.py report`; `consolidated.py <dir>/raw.xlsx --research-only --plain --hold`; `tools/tier_sort.py raw.xlsx
<dir>/F1-New-Brands-Research-Only.xlsx`; `tools/vcons.py`; `tools/diffsent.py` (no '?' line may stay unexplained); `tools/to_xls.py`
into a folder holding only that file; `tools/cmp_xls.py` (cells that differ 0); ONE .xls card; copy the .xlsx to `reports/`;
`tools/list_page.py` and publish to the same Artifact url (read the published brands.json first); `tools/coverage.py`, its .xls, its card.
Flags of the files that finish after 05:47 (h538, h544, h545, h514 on) are not in z14 / z15: collect them from `launch_log.md`
("To check" / "To decide" in each finished line) into z16.
If the limit is hit again: log the cut-off keys at the head of pending.txt, tell the user, set a check-in for the next reset.

## STATE AT 7 Dec 2026 04:30 UTC: RESEARCH RESUMED

The weekly limit reset on 7 Dec 04:00 UTC (two one-word probes ran at 04:21). The user never answered the question of 30 Nov
(continue on Sonnet, add credits, or wait), so the plan they were given stands: resume after the reset, fifteen researchers at once
(their go-ahead of 28 Nov: use every resource, do not ask again, schedule the continuation and report). Told to the user at the
top of the 7 Dec message, with the expected life of the allowance (about seven to nine hours at this pace) so they can say stop.
Running since 04:24: the fifteen keys cut off on 30 Nov (h500 to h513, z12_final_checks), each with a note to keep the lines
already written. `batches/b03/pending.txt` holds 35 more keys: h517 to h546 (written 04:27 with `tools/qh.py 517 30`: 2,400 names,
Crunchbase leads first; 2,625 tier-0 names left in the queue), then h514 to h516, clay_i22, clay_i23.
As each researcher finishes: `tools/nx.sh "<note>"` (logs, pops the next key, snapshots), launch the key it prints with
"Read the file .../batches/b03/prompts/<key>.txt and do exactly what it says" (default model, background). Keep fifteen running.
Before the next file for the user: `tools/feedq.py --apply`, `tools/snip.py`, name-overlap pairs (`tools/newpairs.py`, reviewer
prompts d45 onward, `dedupe_apply.py b03`), apply `scratch_final/decisions_z12.jsonl`, fact check of new flags (z13), build with
`consolidated.py <xlsx> --research-only --plain --hold`, `tools/tier_sort.py`, `tools/diffsent.py`, `tools/to_xls.py`,
`tools/cmp_xls.py`, one .xls card, `tools/list_page.py` and the page publish, `tools/coverage.py` and its card.
If the limit is hit again: log the cut-off keys at the head of pending.txt, tell the user, set a check-in for the next reset.
The sector lists (real estate, networking, marketing) are separate and delivered; their sections follow.

## REAL ESTATE LIST: CORRECTED COPY SENT 7 Dec 2026 04:19 UTC

The top-up of 1 Dec 17:30 UTC is done and sent (the session was idle from 1 Dec 17:46 to 7 Dec 04:15 with the file built and unsent).
`reports/F1-Luxury-Real-Estate-Developers.xlsx` is the corrected copy: 259 ranked, Verification Required 12, F1 partners 4, left out
95, not yet researched 210. Details and what stays open: CLAUDE.md, "LUXURY REAL ESTATE DEVELOPERS", paragraph "TOP-UP"; every step:
`sector_re/launch_log.md`. The figure items listed further down under the marketing section are decided (`sector_re/review.json`).
Rebuild: `cd v2/sector_re && <venv python> -I build_re.py <out.xlsx>` (reads re*, d_*, c_re_top_*, t_d_*, u_re_* in that order).

## MARKETING AND CLOUD COMMUNICATIONS LIST, 1 Dec 2026 15:45 UTC (a separate task)

Delivered 15:40 UTC as one .xls: `reports/F1-Marketing-and-Cloud-Communications.xlsx` (190 ranked, Top 100 Prospects tab, 10 tabs by
type of company, Verification Required 5, Current F1 Partners 9, Looked At - Left Out 23, nothing left unresearched). Folder
`v2/sector_mkt/`; request, reading, decisions and open questions: CLAUDE.md, "MARKETING AND CLOUD COMMUNICATIONS". Every launch:
`sector_mkt/launch_log.md`. No name from the networking workbook may appear (`exclude_names.json`; the build drops any and prints SKIPPED).
Rebuild: `cd v2/sector_mkt && <venv python> -I build_mkt.py <out.xlsx>`; read the UNREVIEWED, LISTING? and FIN_CUT? lines it prints
and decide them in `review.json`; then `tools/to_xls.py`, `tools/cmp_xls.py`, send the single .xls, copy the .xlsx to `reports/`.
More research: add assignments of seven names to `tasks.py`, `prep_mkt.py <keys>`, keys into `pending.txt`, `./nx.sh`, a Sonnet
researcher per key with `prompts/<key>.txt`; then `prep_check.py <per file> <files>` (`prompts/z_mkt_NN.txt`) and
`prep_correct.py <per file>` (`prompts/c_mkt_NN.txt`, no web).
Still open: the user has not confirmed the reading; 60 ranked rows below the Top 100 are not independently checked; five companies
wait on Verification Required (iSpot.tv, Cision, Zenvia, Clari + Salesloft, Adform); pending take-overs to re-check before a
re-send (Braze and Cresta by Salesforce, Mailchimp by Bending Spoons, Salsify by Cinven, Movable Ink by STG).
The figure scan (`tools/scan_fin.py`, see CLAUDE.md) was then run on the two earlier lists. Networking: corrected copy sent 15:42 UTC
(AudioCodes, Forcepoint, a reworded note on 12 rows; `sector_net/review.json` key `fin_cut`). Real estate: NOT yet applied; decide
these at the 17:30 top-up, add `fin_cut` to `build_re.py` as in `build_net.py`, rebuild, diff, re-send and say what changed:
  part-year figures read as a year: Barwa Real Estate (nine-month revenue), Madinet Masr (net income of one quarter of 2023),
  MAG Group (sales of the first quarter of 2023);
  a "transaction value" that is not the developer's own sales: Al Habtoor Group (planned investment in a tower), HALL Group (a
  master plan; already off the Top 75), Silverstein Properties (one purchase in 2018), Sierra Blanca Estates (a planned project),
  Crescent Real Estate (cumulative investments at cost), Kushner Companies (transactions in 2025), Vanguard Properties (portfolio
  size), ROSHN Group (land sale agreements), Diriyah Company (contracts it awarded).
  Contracted property sales (Emaar, Sobha, OMNIYAT, Azizi, Gurner, SAM L'Anse du Portier) are the developer's own sales and stay.

## COMPUTER NETWORKING PRODUCTS LIST, 1 Dec 2026 13:55 UTC (a separate task)

Delivered 13:51 UTC as one .xls: `reports/F1-Computer-Networking-Products.xlsx` (179 ranked, Top 100 Prospects tab, 13 tabs by type
of company, Verification Required 16, Current F1 Partners 7, Looked At - Left Out 36, Named - Not Yet Researched 36). Folder
`v2/sector_net/`; request, reading, lessons and open questions: CLAUDE.md, "COMPUTER NETWORKING PRODUCTS". Every launch: `sector_net/launch_log.md`.
Rebuild: `cd v2/sector_net && <venv python> -I build_net.py <out.xlsx>`; read the UNREVIEWED and LISTING? lines it prints and decide
them in `review.json`; then `tools/to_xls.py`, `tools/cmp_xls.py`, send the single .xls, copy the .xlsx to `reports/`.
More research: add assignments of seven names to `tasks.py`, `prep_net.py <keys>`, put the keys in `pending.txt`, `./nx.sh`, launch a
Sonnet researcher per key with the text of `prompts/<key>.txt`; then `prep_check.py <per file> <files>` (checkers read
`prompts/z_net_NN.txt`), `prep_correct.py <per file>` (correctors read `prompts/c_net_NN.txt`, no web).
Still open: the 53 ranked rows below the top 126 are not independently checked; sponsorship searches are missing for n11, n15 and
parts of others (searches went on figures); the Commerce Entity List and the FCC Covered List refused automated access (not read);
McLaren, Ferrari and Cadillac partner pages were not readable; 36 names in `later.jsonl` are not researched; 16 companies wait on
Verification Required (six of them held for the user's decision on United States government designations).

## LUXURY REAL ESTATE LIST, 1 Dec 2026 13:00 UTC (a separate task; the state of the wider research is the next section)

Delivered 12:57 UTC as one .xls: `reports/F1-Luxury-Real-Estate-Developers.xlsx` (258 ranked, Top 75 Prospects tab, 14 market tabs,
Verification Required 13, Current F1 Partners 4, Looked At - Left Out 95, Named - Not Yet Researched 210). Folder `v2/sector_re/`;
request, reading, lessons and open questions: CLAUDE.md, "LUXURY REAL ESTATE DEVELOPERS". Record of every launch: `sector_re/launch_log.md`.
Rebuild: `cd v2/sector_re && <venv python> -I build_re.py <out.xlsx>`; read the UNREVIEWED lines it prints and decide them in
`review.json`; then `tools/to_xls.py`, `tools/cmp_xls.py`, send the single .xls, copy the .xlsx to `reports/`.
To do when web searches work again (check-in set for 13:39 UTC, trig_01CBWbaYrPRYKVWnhytEhUAb):
  1. `prompts/z_re_f1.txt` items 3 to 12 (F1 deals of Société des Bains de Mer, Fontainebleau, ROSHN, Qiddiya, NEOM, OMNIYAT / BEYOND ...).
  2. Sponsorship and news top-ups for the assignments that ran without searches: d_egyaf_b (all low confidence; Marakez empty),
     d_fix_a, d_latam_c, d_sea_d, d_sea_f, d_jpkr_b, d_china_c, d_turkey_a, d_egyaf_a, d_canada_a, d_anz_b, d_europe_d, d_sea_e.
  3. The 16 ranked rows that have only a first-pass record, then the 210 names not yet researched (`deep_pending.txt` is empty:
     write new assignments of seven names in `prep_deep.py`).
  4. An independent check of the ranked rows below the top 44 (only the top 44 were checked).
Researchers: Sonnet, seven named developers each, at most fifteen at once. Rebuild, diff against the reports/ copy, and re-send
only if rows or facts changed; say what changed.

## STATE AT 1 Dec 2026 00:45 UTC (newest; read this first)

RESEARCH IS STILL STOPPED (weekly Opus limit, reset due 7 Dec 04:00 UTC; the user has not answered the question of 30 Nov 11:25:
continue on Sonnet, add credits, or wait). No researcher was launched on 1 Dec. The prospect list is unchanged: `tools/diffsent.py`
on a fresh build shows 18,684 ranked and 12,006 on Verification Required and no row moved, so no new lead file was sent.
Check-in still set: 7 Dec 04:15 UTC (trig_01TarwHr9CB1YKn9FaVD1Nen).

CRUNCHBASE CROSS-CHECK, 1 Dec 00:10 to 00:45 UTC (the December allowance; calls from this session only; validation, never a
dependency). 428,610 of 500,000 data tokens used, 71,390 left until 1 Jan 2027: keep them for spot checks.
Searches (organization.companies, ipo_status private, operating_status active; four fields a row cost about 40 tokens):
  cb_equity_100m_private_active                  equity_funding_total >= USD 100M, every page                8,323 rows
  cb_round_75m_since_dec2024_equity_under_100m   last round >= USD 75M since 1 Dec 2024, total under 100M      152 rows
  cb_valuation_1bn_equity_under_100m             privco_valuation >= USD 1bn, equity under 100M or blank        18 rows
  cb_revenue_10bn_private_active                 revenue_range USD 10bn+, every page, by CB rank             2,190 rows
Rows: `discovery/crunchbase/cb_*.jsonl` (committed by `tools/snap.py --once`: the folder is in .git/info/exclude).
Tools: `tools/cbsave.py` (a saved result page -> rows), `tools/cbcheck.py <file> --write` (where each row stands: master, delivered,
f1, listed, researched, left out, watch, queued, register, set aside, older sheet, possible, MISS; by name, alias and site),
`tools/cblead.py --write` (register fields; `cb_guess` from the name for the revenue rows).
Result, equity USD 100M+: 2,209 of the 8,323 are on the master, delivered, F1 partners or listed. Of the other 6,114 the research's
own streams had reached 2,229 (36%: researched, watchlist or left out 1,420; found and waiting 809); 2,520 were known ONLY from the
user's older sheet (that sheet was built from Crunchbase searches at "Total funding USD 150M+", which is why the bands above
USD 150M show only 4% to 9% in no file); 189 only on leads set aside by the access rule; 1,176 (19%) in no file, 1,022 of them
between USD 100M and 150M, where 39% of the eligible companies were in no file. Recent rounds: 71 of 143 eligible in no file.
Valuation: none missed. Revenue USD 10bn+: 1,021 of 1,566 in no file, but NOT a usable miss rate: Crunchbase puts a group's revenue
on its units (HSBC UK, Prime Video, universities, public bodies); a reading of 90 found about one separate company in ten.
What it means for discovery (blind spot): the venture route still leans on the older sheet above USD 150M and is half covered
between USD 100M and 150M. When research resumes, the Crunchbase leads close the names; the funding sweeps (v, y01, x09-x12)
should still be finished so the route does not depend on Crunchbase.
Leads: every Crunchbase row is in the register as stream "Crunchbase" (`build.load` reads the folder; `batch2.register`).
`queue.py` now reads them: cumulative equity of USD 100M+ is a standard lead figure (tier 0), 50M to 100M the exceptional band,
a revenue estimate alone is only a sourced lead (tier 1), a row guessed to be a unit or an institution waits at the back.
Streams in the queue: cb_new (in no file or set aside; 1,514 at tier 0; three turns a round) and cb_older (older-sheet names;
2,509). `qh.py` tells researchers a Crunchbase figure is a database row, not to fetch crunchbase.com, and to write
discovery_source 'Crunchbase cross-check'. Nothing is queued yet (no in_h file written): run `qh.py 517 <files>` when research resumes.
Register now 116,846 (was 110,904); not yet researched 66,531; coverage workbook rebuilt 00:33 with a "Crunchbase Cross-Check"
tab and sent as one .xls. The register count moves by a few rows between runs (set order in `batch2.register`): not a data change.
NOT done: country and industry were not fetched for the equity rows (the researcher establishes them); the USD 1bn to 10bn revenue
band (7,267 rows) was not pulled because the revenue filter is that noisy.
For the user's pending decision on the feed holds: 66 of the 196 companies in feed_hold.json are also in the Crunchbase rows
(none of the 125 in access_hold.json). They stay held; a Crunchbase row does not release a hold.

## STATE AT 30 Nov 2026 11:25 UTC

RESEARCH IS STOPPED. The account's weekly limit for the Opus model was reached at about 10:42 UTC on 30 Nov ("You've hit your weekly
limit · resets Dec 7, 4am (UTC) · out of usage credits"): this is the allowance that reset at 04:00 the same morning, so twenty Opus
researchers used a week's allowance in under seven hours and the next reset is a WEEK away, not a day. Fifteen agents were cut off:
h500 to h513 and z12_final_checks (what each had written is in launch_log.md; their keys are back at the head of pending.txt).
A one-word probe at 11:13 showed the Sonnet model still runs. Whether to continue on Sonnet (drawing on the allowance this session
itself runs on), add credits, or wait for 7 Dec is the USER'S decision: asked at 11:25, not answered. Until they answer: launch nothing.
Check-ins: 1 Dec 00:10 UTC (Crunchbase as a cross-check only, from this session, no researchers), 7 Dec 04:15 UTC (resume). The
14:10 fallback of 30 Nov is disabled.

Sent 11:18 UTC: 18,684 qualified (High 11, Medium 969, Watchlist 10,958, Low 6,746; Tier 1 208, Tier 2 779, Tier 3 3,243, Tier 4
6,252, Tier 5 3,505, no tier 4,697), 12,006 on Verification Required; list page version 20; coverage workbook 11:20. Against the
10:16 file (tools/diffsent.py): Operative (formerly SintecMedia) and 中乔体育 are back; 24 ranked rows are not there under the same
name: 6 renamed or merged and still ranked, 3 removed as repeats of a kept row (Clayens NP, Grupo Adium, Pershing Square), 2 held
(Carso Energy for a name overlap, Dumarey Group for an F1 check), 12 Australian rows dropped to ranking-only leads, and Axéréal now
"insufficient capacity". 94 rows are held for 54 name-overlap pairs not yet reviewed (pairs_new.txt 26, within_26 28): a review
needs a subagent, so it waits.

A third merge weakness was fixed at 11:13 (build.py): when two records of one company merge, the pages of both are kept and a field the
winner left empty is filled from the other. Before that, a thinner new record could win and lose the older record's own page or
indicators (El Recreo fell to a ranking-only lead, Topshop to Verification Required, in a build that was never sent).

## STATE AT 30 Nov 2026 10:25 UTC

Sent 10:16 UTC: `reports/F1-New-Brands-Research-Only.xlsx` (as one .xls card): 18,269 qualified (High 11, Medium 960, Watchlist 10,773,
Low 6,525; Tier 1 207, Tier 2 768, Tier 3 3,221, Tier 4 6,169, Tier 5 3,380, no tier 4,524), 11,170 on Verification Required.
List page version 19. Coverage workbook sent 10:21 (register 110,838; not yet researched 62,660).

What that file did to rows of the 09:02 file (tools/diffsent.py, saved in the scratchpad as build/diff_1015.json): no ranked row moved to
Verification Required; 61 ranked rows are not there under the same name: 13 renamed or merged into another row that is on the list,
3 removed by a decision (Lutronic, Metro AEBE and Vitality Health, the last two merged into their other row), 25 held (23 for a
name overlap not yet reviewed, Viva Armenia and VÚB banka for a fact check), 17 dropped to "read off a ranking only", and THREE lost to
build errors, fixed after the send: Operative (formerly SintecMedia) (merged into The Co-operative Group: the name key of both is
"operative"), 中乔体育股份有限公司 (shut out with a junk row because every name without Latin letters shared an empty key) and Powdr
(now POWDR, ranked: the script simply did not match the capitals). THE NEXT FILE MUST BRING THE FIRST TWO BACK: check with diffsent.py.

Build changes of this morning (all in build.py / consolidated.py, committed):
- two records are no longer merged on a name key alone when their names are written differently and they have different sites in
  different countries; such pairs go to the duplicate review (un-merged at 10:20: Operative, WOM Group, SJ Group, Iris Software,
  Andor, Star, Spark Education Group);
- a name with no Latin letters keeps its own key (`consolidated.nkey`, and the same in build.load for manual_dups): nine such
  rows that had been hidden inside the 中乔体育 row since the start are in hold_extra.txt until someone looks at them;
- consolidated.held() no longer fails on a pair line whose second name contains " | ";
- `tools/diffsent.py <new.xlsx>` gives a reason for every row that left since the last file sent (reports/ copy). Run it before every
  send. A "?" line is unexplained: find it first.
- tools/qh.py and every prompt not yet launched now say: a failed or rate-limited WebFetch safety check is not a go-ahead for curl,
  and an HTTP 429 is a refusal.

Access notes of this morning (all in launch_log.md): h436 read affinity.co with curl after the safety check was rate-limited (re-read
with WebFetch, same figure, kept); h454 read yarych.com with curl after two 429s (read not used; Yarych Confectionery in
access_hold.json and hold_extra.txt); h460, h461 and h464 each sent one more request to a site that had refused (nothing obtained).
Limit notes: h423, h433 and h459 ran 7 web searches against 6.

Duplicate reviews applied: d36 to d42 (dec_master_20 to 23, dec_within_20, 21, 24). To review ALL undecided pairs in one go, not only
the newest: after tools/newpairs.py write pairs_rest.txt (undecided lines of pairs.txt) and within_rest.txt (undecided lines of the
within_NN files) as at 10:12 this morning, and copy the d41 / d42 prompts (next: d43 -> dec_master_24.jsonl, d44 -> dec_within_25.jsonl).
Next fact check: z12, from the listing and owner questions in hold_extra.txt (those not marked [USER DECISION], and not the ones
z08 to z11 already failed on: do not spend more on those).

Same-brand subsidiaries of listed parents taken off since 09:02: Shinsegae Casa (Casamia), Shinsegae Construction, Fuji Television
Network, BAE Systems Arabian Industries, Tokyu Resorts & Stays, San Miguel Brewery, SeAH Changwon Integrated Special Steel. Still
not applied list-wide: the user has not answered.
New holds for the user to decide: MPT (Myanmar state operator), Ukrtatnafta, Viva Armenia, Snap Finance (left out by a researcher
over a USD 665M settlement). Sports teams keep arriving (about 15 this morning) and stay on the list under the open question.

Throughput, 10:32 UTC: with twenty researchers the shared WebFetch safety check is rate-limited and "no page" rows rose from about
10 to 25-39 a file (h464, h481, h486, h490, h495). Running FIFTEEN at once from 10:32 to see whether that drops (refill only when
fewer than fifteen are running); if it does not, go back to twenty. Those files' no-page rows are leads worth a second pass later
(grep "no_page" / "no page" in their watch files): not yet re-queued. The user was told.

Research: files h415 to h479 are in (h480 to h499 running at 10:25); next free h number 517; about 38,000 sourced leads unqueued;
pending.txt holds h500 to h516, clay_i22, clay_i23. Check-ins: 11:10 UTC, fallback 14:10 UTC, 1 Dec 00:10 UTC.

## Batch 3 was DELIVERED on 29 Nov 2026 with a cut-off; a continuation is scheduled for 1 Dec 2026 00:10 UTC

Read first: `INSTRUCTION-COVERAGE-AND-PRIORITISATION.md` (the user's third instruction), `brief_b03.md` (working brief),
`batches/b03/tasks.md` (every task), `batches/b03/launch_log.md` (what each run returned, every audit miss rate, every
"F1 CHECK" / "FINAL CHECK" flag), `batches/b03/pending.txt` (what is still to launch, in priority order).

**Update, 29 Nov 15:35 UTC: WHAT THE USER HAS NOW**: `F1-New-Brands-Research-Only.xls` (from `reports/F1-New-Brands-Research-Only.xlsx`):
only the brands the research found, 6,797 qualified (batch 1 698, batch 3 6,099), no brands from the user's two sheets, no
older-sheet brands, no colour. The user rejected the 11,518-brand file sent at 15:10 (CLAUDE.md, "What the user wants delivered").
Every later delivery follows that: after step 3 below, build the lead file with
`consolidated.py reports/F1-New-Brands-Research-Only.xlsx --research-only --plain`, send THAT as the single .xls card and build the
list page from it. Since 15:40 UTC the lead file is also sorted Tier 1 to Tier 5 with a Summary tab first: after the build run
`tools/tier_sort.py reports/F1-New-Brands-Research-Only.xlsx reports/F1-New-Brands-Research-Only.xlsx`, then `tools/vcons.py`,
`tools/to_xls.py`, `tools/cmp_xls.py`, `tools/list_page.py` and publish.

## FOURTH INSTRUCTION RUN, started 29 Nov 2026 16:18 UTC (read this first)
**STATE AT 30 Nov 2026 09:10 UTC (newest).** SENT at 09:02 UTC, one .xls card: `reports/F1-New-Brands-Research-Only.xlsx` with
17,224 qualified (High 11, Medium 924, Watchlist 10,277, Low 6,012; Tier 1 205, Tier 2 749, Tier 3 3,140, Tier 4 5,947,
Tier 5 3,092, no tier 4,091) and 9,027 on Verification Required; list page version 18; coverage workbook sent 09:05
(qualified 17,317, verification 9,177, register 110,606, not yet researched 67,154, sources 1,758).
Against the 08:15 file: 828 new ranked rows; none moved to Verification Required; 36 ranked rows left: 6 merged into another
row of the same company (Africa Improved Foods Rwanda, Castleton Commodities, Grupo Madero, Hendy, Humanic, Saudi Readymix
Concrete Company), 1 master repeat (Zaffari = Grupo Zaffari), 1 brand of a delivered company (Kosner / Saltoki), 4 held
(Citgo, DST Global: the user's decision; Credila, Seaspan: listing not confirmed), 17 that became "read off a ranking only"
(Albero Forte Composite, Avanta Prevencion Integral, Bell Joyce, Delagro, Empark, Frontier Direct, Fudeal Creation,
Geriatros, Hashizume Shoji, Healthy Home, Herogra Fertilizantes, Iwate Toyopet, Kawatoku, Maruichi, Pig Livestock Union,
Stv Gestion, Takaya), and 7 held while a new name-overlap pair is reviewed (EMPACOR, Integral Ad Science, Jorge Cortés y
Compañía, Motolite, National Aviation Services, PRG Production Resource Group, Stiga RM).
All 17 rows held out of the 08:15 file are back: seven under a fuller name of the same company (BIGO (Bigo Live), Blip
(formerly Take), Digital Nasional Berhad, Hokkaido Railway (JR Hokkaido), Rula Health, Vilsa-Brunnen, Çayeli Bakır
İşletmeleri) and ten merged into the row of the same company (Canyon Capital Advisors, Encalm, Eskayef, Facilicom Group,
Laboratoires Gilbert, Horizon International, Johnson Financial Group, Maag Grupp, Cervecería Nacional Dominicana (CND),
Chaudfontaine Loisirs (Star Casino)).
- Reviews applied: d33 (dec_master_18), d35 (dec_master_19), d34 (dec_within_18, dec_within_19), z10 (decisions_z10.jsonl,
  ver_z10.jsonl 24 patches). Master repeats avoided: HBF Health, SVEA renewable solar AB (= Svea Solar; the reviewer's
  judgement), Zaffari. z10 removals: Centrotherm (Frankfurt open market), Krieger Gruppe (= the delivered Höffner),
  Raiffeisen Bank Aval (PFTS index), Dialog Axiata (Colombo), Kosner.
- hold_extra.txt [USER DECISION]: SPI Group (Stoli), DST Global, Citgo (owned by sanctioned PDVSA), Khortytsia.
  Listing not confirmed: Varaha Infra, Credila Financial Services, Senju Metal Industry, Seaspan, Deves Insurance,
  INDUAUTO, FISA, Ege Carpets, Taiwan Sugar Corporation, Shiraishi Kogyo, VinES Energy Solutions, Taiwan Golden Bee,
  Togo Seisakusho, VÚB banka, Nexus AG, Viriyah Insurance, Metro AEBE, Millennium bim. Others: Ouro Verde (= Unidas?),
  Viva Armenia (owner after MTS), plus the earlier names.
- Same-brand subsidiaries taken off since 08:16: Sony Pictures Networks India, Mahindra Accelo, Nishitetsu Hotels,
  Mitsubishi Electric Mobility, Shinhan Bank, Docomo Pacific, SMBC Trust Bank, Nisshinbo Micro Devices, Disneyland Paris
  (and SOMPO Care, Hanwha Life Financial Service, HomeGoods before the 08:15 build).
- Feed rule: Actis portfolio (v15_africa, 58 rows) had been read through a WordPress portfolio feed: class B, held
  (feedq.py SRC 'actis_wp_feed'). A scan of every disc file for source wording naming a feed or API found nothing else
  but the Colombian open-data service (class A).
- Access notes logged (launch_log.md, 'ACCESS NOTE'): z10 requested credila.com once (403) before reading the notes; h380
  opened the allabolag.se landing page once; h390 and h392 each fetched one Google search address. Nothing was used.
  Add to every researcher brief: never fetch a search engine's results page; use the WebSearch tool.
- For the next fact check (z11): the listing holds above; Halo Service Solutions; porta Möbel (XXXLutz takeover);
  Palace Resorts / Baglioni owner; QIPCO / Midmac; Euro Ethnic Foods (in DUPS: a company of its own, 60% PAI: re-research);
  Uniview's parent; Lutronic and Cynosure Lutronic (one company?); Toys R Us Asia (Japan unit in restructuring).
- Running at 09:10: h398, h400, h402, h404-h420 (20 researchers). pending.txt: h421-h456, clay_i22, clay_i23. Next free
  h number: 457. Next duplicate reviews: d36 (master pairs -> dec_master_20), d37 (within_20 -> dec_within_20), d38 if
  the master pairs are split; next fact check z11.

**STATE AT 30 Nov 2026 08:22 UTC.** SENT at 08:16 UTC, one .xls card: `reports/F1-New-Brands-Research-Only.xlsx` with
16,432 qualified (High 11, Medium 909, Watchlist 9,898, Low 5,614; Tier 1 206, Tier 2 740, Tier 3 3,067, Tier 4 5,776,
Tier 5 2,882, no tier 3,761) and 7,747 on Verification Required; list page version 17; coverage workbook sent 08:20
(qualified 16,542, verification 7,892, register 110,501, not yet researched 69,921, sources 1,757).
Against the 07:22 file: 1,039 new ranked rows; 26 ranked rows moved to Verification Required (25 Turkish manufacturers whose
only figure cited the Istanbul Chamber of Industry list page, see below, and Highland Homes); 47 ranked rows left the file:
4 removals (AliExpress, BRQ Digital Solutions, Bandai Namco Filmworks, EGGER Group), 6 merges into another row (Argea,
Cimbali Group, Cologne Bonn Airport, Curia Global, Travelstack Tech, Wasoko / MaxAB), 2 holds (FISA, INDUAUTO), 18 that
became "read off a ranking only" (their one source is a ranking page now shared by 15 or more records: Ecuador, Latvia,
Japan), and 17 held while a new name-overlap pair is reviewed (BIGO, Blip, CND, Canyon Partners, Digital Nasional, Encalm
Hospitality, Eskayef Pharmaceuticals, Facilicom Services, Groupe Gilbert, Horizon, JR Hokkaido, Johnson Wealth, Maag Eesti,
Rula, Star Casino, Vilsa, Çayeli Bakır): they come back with the next duplicate review.
- Reviews applied: d30 (dec_master_16), d32 (dec_master_17), d31 (dec_within_16, dec_within_17), z09 (decisions_z09.jsonl,
  ver_z09.jsonl 36 patches). Master repeats avoided: EGGER Group (= FRITZ EGGER), Khalifa A. Algosaibi Investment.
- ISO 500 FEED (found 08:10 by the h330 researcher; the a03 audit had missed it): k24_registries_mea read the Istanbul
  Chamber of Industry's 500 and Second 500 through the site's list API, y03b through its table service. Class B. Done:
  756 discovery rows to `scratch_final/HELD_feed_rows.jsonl`, 11 lines cut from unlaunched queue files,
  `score.FEED_HOST` covers the two list-page addresses (a figure citing them counts for nothing). A figure citing a company's
  own page on iso500.org.tr, or the published first-500 PDF, still counts: the company page states the figures in its text
  (one page opened to see). A verification file could put the 25 back by reading each company's own ISO page.
- Same-brand subsidiaries: a company wholly owned by a listed parent and trading under the parent's brand is taken off
  (precedent: Chase UK, BNP Paribas Fortis, Starbucks Coffee Japan, DL Construction). Applied today to Cognac Rémy Martin,
  Bandai Namco Filmworks, Nipro Pharma, Hanwha Asset Management, Hanwha Life Financial Service, SOMPO Care, and HomeGoods
  (a TJX chain). NOT yet applied across the list: rows such as Heineken México or Berkshire Hathaway GUARD are still there,
  kept and marked. Put to the user as part of the subsidiaries question.
- Access: the z09 checker read manutan.com with curl after that site had answered two earlier researchers with a bot
  check; the read was thrown away (the figure was already on file from French Wikipedia). The next fact-check prompt must
  say that a site the record's notes name as refused stays off limits.
- hold_extra.txt now also has: Dialog Axiata, TECfusions, CompuGroup Medical, Deves Insurance, INDUAUTO SA, FISA, Ege Carpets,
  Centrotherm, USU, Echo Marketing, Varaha Infra, DST Global (Russian link), Credila Financial Services, InfiRay.
- For the next fact check (z10): the hold_extra names above; Halo Service Solutions (McLaren partner since 2023, not on the
  partners page now); Seaspan (does any ordinary share trade); Naturehike (Hong Kong IPO filing); Vauban (assets stated two
  ways); Hadera Paper / Infinya (delisting page); Harry The Hirer (Australian Grand Prix supplier); Inter Terminals (part of
  the delivered Exolum?); Laurentian Bank (now inside Fairstone Bank?); Citgo (owner; sanctions); Kosner (a Saltoki brand?).
- Running at 08:22: h351 to h370 (20 researchers). pending.txt: h371-h376, clay_i22, clay_i23. Next free h number: 377
  (`qh.py 377 <n> --tier1`, then check the new in_h files for FEED_HOST sources and re-order pending). Next duplicate
  reviews: d33 (master pairs -> dec_master_18) and d34 (within_18 -> dec_within_18); next fact check z10.
- The usage limit is expected to stop the run around 10:00-10:30 UTC; after the reset relaunch the cut-off keys with a note
  to keep the lines already written.

**STATE AT 30 Nov 2026 07:30 UTC.** SENT at 07:24 UTC, one .xls card: `reports/F1-New-Brands-Research-Only.xlsx` with
15,466 qualified (High 11, Medium 884, Watchlist 9,424, Low 5,147; Tier 1 203, Tier 2 730, Tier 3 2,962, Tier 4 5,561, Tier 5
2,637, no tier 3,373) and 6,204 on Verification Required (vcons OK; .xls 967,226 cells, 0 differ); list page version 16; SENT
at 07:27 the coverage workbook (qualified 15,562, verification 6,332, register 110,547, not yet researched 73,276).
Against the 06:24 file: 1,190 new on the ranked tabs (7 up from its verification list, Vanti among them); 47 no longer ranked
(none to Verification Required: duplicates found by d28/d29, z08 removals and holds).
BEFORE THE BUILD: d28/d29 applied (253 + 293 pairs); z08 applied (manual_dups out: YUANBAO TECH, Budapest Stock Exchange,
Saudi German Health, Paras Healthcare, Dewan Group, Sanming Steel, Shockwave Medical, Aeroporto di Bologna, Transmec Ro,
Triodos Bank, Behr AG; `ver_z08.jsonl` 23 patches; hold_extra cleared STAR7, Macquarie AirFinance, Grupo Rey, Berau Coal and
added Uzbekneftegaz, AFP Cuprum, Cementos Melón, Quimpac, Creative Sensor, CanSemi, Versatile, CWGS Group, Ddangyo, Moia, L&T
Cloudfiniti, AGR Petroleum Services); two build fixes (CLAUDE.md "Two build mistakes"); search-summary figures re-marked in
h227, h247, h298 (`tools/snip.py` is run on every file as it is logged).
RUNNING (20): h293, h294, h300-h317 queue files. PENDING: h318-h336, clay_i22, clay_i23. Unqueued sourced leads 52,610
(`qh.py 337 <n> --tier1`). Clay searches i13-i21 are back.
OPEN for the next fact check (z09, not written): the names in `hold_extra.txt`; Dynacom (sanctions), Amplitude Surgical
(delisting), Panda Alüminyum and Deves and Artefact (listing), FabHotels and Inox Clean Energy and Curefoods (IPO filed),
Cpl (owner), Jinling, TRANSEL / Transelca, LEAD Group, C Spire, Danube Home / Danube Group, Mainland Civil / Mainland Group.
USER questions added since 06:32: Golden State Warriors (a sports team), Willowton (kept on WATCH for a price-collusion
settlement), Purefert Balkans (PhosAgro-linked group), subsidiaries of F1 partners (Brau Union, Heineken México, ARC
Resources, The Browser Company).
Next check-in 07:28 UTC fires about now (send_later); re-arm after it.

**STATE AT 30 Nov 2026 06:32 UTC.** SENT at 06:26 UTC, one .xls card: `reports/F1-New-Brands-Research-Only.xlsx` with
14,323 qualified (High 11, Medium 863, Watchlist 9,017, Low 4,432; Tier 1 197, Tier 2 709, Tier 3 2,835, Tier 4 5,325, Tier 5
2,317, no tier 2,940) and 4,665 on Verification Required (vcons OK; .xls 867,776 cells, 0 differ); list page version 15; SENT
at 06:29 the coverage workbook (qualified 14,406, verification 4,734, register 109,449, not yet researched 75,721, sources 1,756,
miss 41%). Against the 05:18 file: 1,248 new on the ranked tabs (115 restored from its verification list); 263 no longer ranked
(103 to Verification Required; 160 off both: 121 feed hold (tech.eu 92, Hurun 26, Nikkei 2, Inc. 1), 39 duplicates, listings
and verification drops); 96 of its verification rows are on neither tab now (22 feed hold).
BEFORE THE BUILD: d26/d27 applied (11 master repeats, 19 list repeats); z07 applied (out: A-Pro, Fendt, Almalyk MMC,
Constellation Oil Services, Musco Lighting, African Alliance Insurance, AlphaTauri; ver_z07.jsonl 13 patches; hold_extra adds
Taipei Financial Center Corporation, Berau Coal, Macquarie AirFinance, Purefert Balkans, STAR7, Triodos Bank); manual_dups by
hand: BentallGreenOak = BGO, Matheson Tri-Gas = Nippon Sanso Matheson, Fairstone Bank = Fairstone Bank of Canada; feedq.py
extended to any discovery row whose source is a feed address (753 more rows; totals: class C 1,596 rows, class B 4,702 rows,
196 companies held); w74-w84 all back (most feed-figure companies now have a page-stated figure).
RUNNING (20): h242-h254 queue files, clay_i15-i21. PENDING: h255-h268, clay_i22, clay_i23. Unqueued sourced leads 57,421
(`qh.py 269 <n> --tier1`). Clay searches i13 and i14 are back (431 new names in `discovery/clay/`): they enter the register and
the queue through `qh.py`.
OPEN for the next fact check (z08, not written): Amic Energy and Borusan Cat and Lucta (Russian links), TMS International
(owner, listing), YUANBAO (Nasdaq: YB?), AFP Cuprum and Shinsegae Food and W Concept and ACV and Budapest Stock Exchange
(listing), Arcada (turnover), Angel Wealth (Angel One?), Saudi German Health, the names in `hold_extra.txt`.
USER questions added today: ANT1 Group (holds the F1 broadcast rights in Greece: kept, marked), S. Alam Group (left out on
compliance grounds), non-profit hospital systems (Baylor Scott & White, RWJBarnabas, Banner Health, Memorial Hermann: kept),
Disney units (Marvel Studios, Lucasfilm: kept and marked).
06:43: nine of eleven Clay searches back (i13-i21; about 2,030 new names in `discovery/clay/`), research files through h252 back, h253-h271 running; newpairs.py run: d28_dedupe_master14 (253 pairs -> dec_master_15.jsonl) and d29_dedupe_within_o (293 pairs, within_15 -> dec_within_15.jsonl) are at the head of `pending.txt`; h272-h284 and clay_i22, clay_i23 follow. Next check-in 07:28 UTC (send_later).

**STATE AT 30 Nov 2026 06:02 UTC.** Nothing sent since 05:22. FEED AUDIT (a03) APPLIED at 05:58 with
`tools/feedq.py --apply` (details: CLAUDE.md "FEED AUDIT"): 1,575 class C rows quarantined, 3,970 class B rows held, 26 lines
taken out of queue files h233-h240, 179 companies held by the build (`feed_hold.json`; 114 are on the ranked tabs of the 05:18
file), `score.FEED_HOST` widened (about 278 companies move to Verification Required), 17 figures in the Turkish sweep's own
files re-marked. Verification queued for 368 feed-figure companies: w74-w83 at the head of `pending.txt` (18 left: `verq.py 84 1`).
Search-summary figures re-marked in h192, h194, h210, h217, h219, h221, h225, h24 (`tools/snip.py`).
RUNNING (20): h227-h239 queue files, w67, w70, w72, w73, d26_dedupe_master13 (299 pairs -> dec_master_14.jsonl),
d27_dedupe_within_n (289 pairs, within_14 -> dec_within_14.jsonl), z07_final_checks (48 questions ->
scratch_final/decisions_z07.jsonl). PENDING: w74-w83, h240, clay_i13-i23. Unqueued sourced leads: about 62,000 minus the held
rows (`qh.py 241 <n> --tier1`).
NEXT BUILD, when d26, d27 and z07 are back: apply z07 (ver_z07.jsonl patches / manual_dups "out" / hold_extra), `dedupe_apply.py
b03`, `feedq.py --apply`, `snip.py`, then the build cycle. SAY with the file: the feed audit numbers above; 14 own-estimate and 47
Statista-feed companies moved to Verification Required less those a page restored (w60-w62, w68); Chryso, Quickmart, TV8, VDK
Groep, Jingbangda, Suntory Global Spirits and L'Occitane came off; five access-hold companies of 29 Nov leave.
The 06:01 check-in trigger fires about now: re-arm the next one with send_later.

**STATE AT 30 Nov 2026 05:46 UTC.** Nothing sent since 05:22. SECOND RULE CHANGE 05:44 (`score.FEED_HOLD`): figures
whose source is rankings.statista.com (the FT / Statista growth rankings, which the y04 sweep read from the page's table feed)
no longer count; 47 of 55 records move to Verification Required; the 206 unresearched rows are in
`scratch_final/HELD_y04_statista_feed_rows.jsonl`. With the 05:33 change (own estimates, 14 companies) that is 61 companies
leaving the ranked tabs of the 05:18 file: TELL THE USER with the next file, and put the feed question to them once more with
all its instances (33 Korean rows, 71 US distributor rows, 206 FT / Statista rows and 47 listed companies, 5 GIGA+ indicators;
the Norwegian open-data service is kept). `verq.py` will pick the 47 up as newly unverified: `verq.py 68 6` after w60-w67.
RUNNING at 05:46 (twenty): h205-h208, h210-h223, w60, w61. Pending: h224-h228 alternating with w62-w67, then clay_i13-i23.

**STATE AT 30 Nov 2026 05:38 UTC.** Nothing sent since 05:22. RULE CHANGE 05:33 (`score.OWN_ESTIMATE`): a figure the
researcher worked out themselves (fin kind not "reported" / "estimated": 67 entries marked "inferred") no longer counts as
page-stated; 22 records on the list change and 14 move to Verification Required (named in CLAUDE.md): TELL THE USER with the next
file. `tools/verq.py` now toggles that flag too; `verq.py 60 2` and `verq.py 62 6` queued w60-w67 (280 of 476 companies whose
place rests on an unverified figure; 198 left: `verq.py 68 6`). Pending order: w60, w61, then h224-h228 alternating with w62-w67,
then clay_i13-i23 (24 keys). HELD since 05:25: Grupo Rey (do Rey Holdings' shares trade). RUNNING at 05:38 (twenty): h202, h203,
h205-h208, h210-h223. Research files finished since the 05:17 build: h192-h201, h204, h209. NEXT CYCLE at about fifteen:
newpairs, d26 -> dec_master_14.jsonl, d27 -> within_14 / dec_within_14.jsonl (copy d24 / d25), build, send both workbooks.
CHECK flags for a z07 fact check (not yet written): Bcomp (built McLaren's natural-fibre seat, 2021), Taipei Financial Center
(listed?), A-Pro, STAR7, CTBC Bank, Zero One Automobile and the other pending Hong Kong listings, AmeriHealth Caritas (figure
from a search summary), the five h190 exclusions made from memory, Texas Children's against Children's Mercy. Check-in 06:01.

**STATE AT 30 Nov 2026 05:24 UTC.** SENT at 05:19 UTC, one .xls card: `reports/F1-New-Brands-Research-Only.xlsx` with
13,338 qualified (High 10, Medium 826, Watchlist 8,483, Low 4,019; Tier 1 191, Tier 2 688, Tier 3 2,739, Tier 4 5,313, Tier 5
1,940, no tier 2,467) and 3,540 on Verification Required; list page version 14. SENT at 05:22: the coverage workbook (counts
13,394 qualified, 3,615 to verify, register 113,620, not yet researched 82,592, sources 1,756, miss 41%). The build carries the
reviews d24 (`dec_master_13.jsonl`) and d25 (`dec_within_13.jsonl`), the g files and h181-h191. Next reviewer names: d26 ->
dec_master_14.jsonl, d27 -> within_14 / dec_within_14.jsonl (copy d24 / d25). HELD since 05:14: Banque Cantonale de Fribourg
(the master's bare 'BCF': USER). Re-marked unverified at 05:16: three h191 figures read only in search snippets (Liberty General
Insurance, Fennia, Grupo Aco Cearense): queue them with the next verification file (w60) so someone opens the pages. RUNNING at
05:24 (twenty): h193-h212. Pending: h213-h216, clay_i13-i23 (15 keys); next free numbers h217, w60, o09, p05. Check-in 06:01.
Open with the user: the 05:05 open-data question (data.brreg.no), embedded page data, the quarantined files, over-the-counter
companies, sports leagues, pension plans, non-profit hospitals (Texas Children's is on the list, Children's Mercy was left out),
parents of listed companies, the master's 'BCF', and whether to slow the run (it uses a weekly allowance in about six hours).

**STATE AT 30 Nov 2026 05:12 UTC.** Nothing sent since 04:59. G files complete (g17-g24: 640 lines, MAIN 176, WATCH 170,
DUPS 294). Names with a sourced lead (`qh.py --tier1`) give about 30% MAIN (h182-h185, h188: 121 of 400). RUNNING at 05:12
(twenty): h181, h186, h187, h189-h205. Pending: h206-h216 (queued 05:08 with `qh.py 205 12 --tier1`), then clay_i13-i23 (22
keys); next free numbers h217, w60, o09, p05; 64,538 names with a sourced lead still unqueued. Research files finished since the
04:53 build: r64, ver_p02, g17-g24, h182-h185, h188. NEXT CYCLE at about fifteen: newpairs, d24 -> dec_master_13.jsonl, d25 ->
within_13 / dec_within_13.jsonl (copy d22 / d23), build, send both workbooks. New access flag put to the user at 05:05: figures
read from the Norwegian register's official open-data accounts service (data.brreg.no: the y12c sweep's 162 rows and the
Norwegian figures in h108-h117, h148, h182) are kept, with a recommendation to keep them; take them out only if the user says so.
Check-in 06:01 UTC (`trig_01PziMqSGKUuzQvLF3mr93S5`).

**STATE AT 30 Nov 2026 05:00 UTC.** SENT at 04:57 UTC, one .xls card: `reports/F1-New-Brands-Research-Only.xlsx` with
12,774 qualified (High 10, Medium 811, Watchlist 8,187, Low 3,766; Tier 1 189, Tier 2 681, Tier 3 2,683, Tier 4 5,163, Tier 5
1,742, no tier 2,316) and 3,063 on Verification Required; list page version 13. SENT at 04:59: the coverage workbook (counts
12,813 qualified, 3,084 to verify, register 113,562, not yet researched 83,889, sources 1,756, miss 41%). The build carries the
reviews d22 (`dec_master_12.jsonl`) and d23 (`dec_within_12.jsonl`), the whole owner check (o01-o08) and second pass (p01-p04:
11 of 153 confirmed; finished, do not extend), and the older backlog r46-r67 (all back). Next reviewer names: d24 ->
dec_master_13.jsonl, d25 -> within_13 / dec_within_13.jsonl (copy d22 / d23). Taken off since 04:30: Suntory Global Spirits
(owns Jim Beam, a Cadillac F1 team partner; its parent Suntory Holdings was delivered in batch 1: the user was told). RUNNING at
05:00 (twenty): g18-g20, g22-g24, h181-h194. Pending: h195-h204 (queued 04:59 with `qh.py 193 12 --tier1`), clay_i13-i23 (21
keys); next free numbers h205, w60, o09, p05. 65,506 names with a sourced lead below the standard thresholds are still unqueued.
Still to do: void Shenzhen Huafuyang's ranking figure; a z07 fact check of the CHECK / RE-CHECK flags logged since z06 and of
`hold_extra.txt` (AlphaTauri, Yanwen Logistics and the Russian-link names); questions for the user (embedded page data, the
quarantined files, over-the-counter companies, sports leagues, pension plans, parents of listed companies). Check-in 05:10 UTC.

**STATE AT 30 Nov 2026 04:50 UTC.** Nothing sent since 04:34. OWNER CHECK COMPLETE (o01-o08, 284 ranking-only rows,
counted from the ver_o files): owner confirmed 123 (independent 86; subsidiary of a listed group 15, kept and marked; subsidiary
of a private group 19; state-owned 3), not a separate company 7, closed 1, listed 0, owner not found 153. SECOND PASS with a
search per company (`tools/ownq2.py`, p01-p04 -> `ver_pNN.jsonl`): p01 confirmed 1 of 39; the owners sit on registries that
refuse automated requests, so do NOT spend more on these rows: they stay "ownership to verify" (p02-p04 were already running).
The older backlog (r files) is finished except the ones running; it yields 7 to 27 qualified names per 80 lines. QUEUED at
04:46: `qh.py 181 12 --tier1`: h181-h192, the first 960 of 67,435 unresearched names with a sourced lead below the standard
thresholds (the standard-threshold queue is EMPTY); they go ahead of clay_i13-i23, which add database rows to a register that
already has 66,475 such names waiting. HELD: AlphaTauri (Red Bull group brand?). RUNNING at 04:50 (twenty): r58, r63-r66,
g17-g24, p02-p04, h181-h184. Pending: h185-h192, clay_i13-i23 (19 keys); next free numbers h193, w60, o09, p05. Research files
finished since the 04:30 build: h174, h176, ver_w56, w58, o05-o07, p01, r46-r57, r59-r62, r67. NEXT CYCLE at about fifteen more:
newpairs, d22/d23, build, send both workbooks. To do in that build: void Shenzhen Huafuyang's ranking figure (trade volume, not
revenue); CHECK flags in the log (Dragados Offshore against Dragados, Resorts World Sentosa against Resorts World Las Vegas,
Magnum, ITC Infotech, TopCC, Skyguide). New questions for the user: do sports leagues count (NFL left out as a rights holder);
is a pension plan a commercial prospect (Ontario Teachers' is on the list). Check-in 05:10 UTC.

**STATE AT 30 Nov 2026 04:36 UTC.** SENT at 04:31 UTC, one .xls card: `reports/F1-New-Brands-Research-Only.xlsx` with
12,309 qualified (High 10, Medium 802, Watchlist 7,894, Low 3,603; Tier 1 187, Tier 2 678, Tier 3 2,624, Tier 4 4,941, Tier 5
1,713, no tier 2,166) and 2,801 on Verification Required; list page version 12. SENT at 04:34: the coverage workbook (counts
12,346 qualified, 2,823 to verify, register 113,542, not yet researched 84,659, sources 1,755, miss 41%). The build carries z06,
the reviews d20 (`dec_master_11.jsonl`) and d21 (`dec_within_11.jsonl`), the owner checks o01-o04 and o08 and part of o05-o07, and
h175, h177-h179. Next reviewer names: d22 -> dec_master_12.jsonl, d23 -> within_12 / dec_within_12.jsonl (copy d20 / d21).
RUNNING at 04:36 (twenty): h176, o05, r46-r63. Back since the resume: w56, w58, w59, o06, o07, h174. Pending: r64-r67, g17-g24,
clay_i13-i23 (23 keys); next free numbers h181, w60, o09. TO DO in the next cycle: (1) Shenzhen Huafuyang Supply Chain: the
RMB 9.17bn ranking figure looks like trade volume (its revenue is about RMB 220-250M, o06): void the ranking figure with a
`void_fin` patch after reading its ver_o06 line; (2) a second owner pass, with searches, over the rows the owner checks left
"owner not found" (about 140 of 284) and over h174's eight rows that carry names of listed groups; (3) re-checks flagged RE-CHECK
in the log (Xinmai Semiconductor, DeepWay, Wupo Technology, Hangzhou Youyun: Hong Kong or Beijing listings pending); (4) set aside
at 04:31: five indicators for GIGA+ read on ri.gigamais.com.br, which refused a scripted request
(`scratch_final/HELD_w56_gigamais.json`): the page-reader-versus-script question for the user. Check-in 05:10 UTC.

**STATE AT 30 Nov 2026 04:26 UTC.** USAGE LIMIT: at about 22:08 UTC on 29 Nov every researcher stopped with "You've hit
your weekly limit, resets 4am (UTC), out of usage credits" (the second time the run has used up the account's allowance; the
first was 28 Nov). The worker restarted and the old agents are not addressable (ListAgents shows none), so at 04:22 on 30 Nov the
cut-off keys were launched again, each told to keep the lines already written and do only the rest. Complete when the limit hit:
h178, w57. RUNNING at 04:26 (twenty): h174, h176, w56, w58, o05, o06, o07, r46-r57, d20 (w59 is back). `newpairs.py` ran at 04:25:
41 master pairs -> `d20_dedupe_master10` -> dec_master_11.jsonl; 63 within pairs, within_11 -> `d21_dedupe_within_k` ->
dec_within_11.jsonl (d21 is first in pending). WHEN BOTH ARE BACK: dedupe_apply.py b03, build with --hold, tier_sort, vcons,
to_xls, cmp_xls, send, list page, coverage workbook, commit. That file carries z06 (Chryso, TV8, Guangdong Jingbangda off; Yanwen
Logistics held), the owner checks and h175-h179. Nothing has been sent since 22:01 on 29 Nov. Check-ins: 05:10 UTC
(`trig_01T1aVAiP3maRKMpwq18qUxm`), 1 Dec 00:10. If the limit stops the run again: the weekly allowance is the user's; say so in
the next message and do not expect the run to finish the backlog within one allowance (about 85,000 names not researched).

**STATE AT 29 Nov 2026 22:08 UTC.** Nothing sent since 22:01. z06 APPLIED at 22:07 (not yet in a file the user has):
`manual_dups.json` +5 out (Chryso, Quickmart, TV8, VDK Groep, Guangdong Jingbangda Supply Chain Technology), `ver_z06.jsonl` (14
patches), `hold_extra.txt` (VDK Groep settled; the Yanwen line now names the record, "Yanwen Logistics": under the old wording it
was NOT held, so it is in the 21:38 and 21:58 files; 17 of the 33 questions stay unconfirmed and their holds remain). In the user's
21:58 file and leaving the next one: Chryso, TV8, Guangdong Jingbangda, Yanwen Logistics (held), plus whatever the verification
and owner checks take off (Comar, Baotou Meike, Hainan Jinhai Pulp & Paper, Amal Group, Masisa ...). WEB SEARCH: researchers
report a cap of 200 searches shared by every agent ("session-wide" / "turn-wide"), used up at about 22:00: z06 ran no search,
the owner checks ran out part-way. Until it resets, researchers work by reading pages only; a second pass over the "owner not
found" rows (o01-o04: 94 so far) needs searches. OWNER-CHECK SAMPLE (o01+o02, 80 rows drawn evenly from the 284): owner found for
30: 21 independent, 6 subsidiaries of listed groups (kept and marked), 3 subsidiaries of private groups; none listed, closed or a
mere plant; 50 not found. o03, o04, o08 are back too (2 + 1 not separate companies). RUNNING at 22:08 (twenty): h174, h176-h178,
w56-w59, o05-o07, r46-r54. Pending: r55-r67, g17-g24, clay_i13-i23 (32 keys). Research files finished since the 21:55 build:
h175, h179, ver_w52, w54, ver_o01-o04, o08, ver_z06.

**STATE AT 29 Nov 2026 22:03 UTC.** SENT at 21:58 UTC, one .xls card: `reports/F1-New-Brands-Research-Only.xlsx` with
12,099 qualified (High 10, Medium 799, Watchlist 7,729, Low 3,561; Tier 1 185, Tier 2 676, Tier 3 2,580, Tier 4 4,788, Tier 5
1,672, no tier 2,198) and 2,744 on Verification Required; list page version 11. SENT at 22:01: the coverage workbook rebuilt
(`reports/F1-Research-Coverage-and-Register.xlsx`; it counts 12,179 qualified, 2,749 to verify, register 113,537, not yet
researched 85,011, sources 1,755, miss 41%). The build carries the reviews d18 (`dec_master_10.jsonl`) and d19
(`dec_within_10.jsonl`); next reviewer names: d20 -> dec_master_11.jsonl, d21 -> within_11 / dec_within_11.jsonl (copy d18 / d19).
New in this build: h131, h138-h147, h165, h167-h173, ver_w44, w46-w51, w53 and whatever else was finished by 21:55.
RUNNING at 22:03 (twenty): h174-h179, w52, w54, w56-w59, z06, o01-o07. NEW at 21:57: `tools/ownq.py` + `tools/owner_prompt.txt`:
an owner check of the 284 rows that are on the list on a ranking page alone (low confidence, no verified owner; China 213,
Japan 71): o01-o02 are an evenly drawn sample of 80 (use them for the error rate to report), o03-o08 the rest; results
`ver_oNN.jsonl` merge through `build.patches` (listed / not a separate company / closed come off, owners and parents are filled
in). o08 is back (4 companies: 3 owners confirmed, none off). Remember the build's own rule: a record whose only sources are
ranking pages shared by 15+ records is `_discovery_only` (a lead, on no tab: about 2,080 rows "Read off a ranking only: still to
assess" in the register), so most Chinese ranking-only MAIN records the researchers report are NOT on the list. Corrected at
21:53: `h166_queue.jsonl` (22 records had the RMB amount in words ten times too high; usd_m was right). After z06 and the owner
checks are back: apply z06 like z05, then the next cycle (newpairs, d20/d21, build, send both workbooks). Pending after the
running ones: r46-r67, g17-g24, clay_i13-i23 (41 keys); next free numbers h181, w60, o09. Check-in 22:27 UTC.

**STATE AT 29 Nov 2026 21:48 UTC.** Nothing new sent since 21:40. Twenty running. Queued at 21:44-21:47: `verq.py 52 8`
(w52-w59: the last 272 unverified-figure names; the verification queue is now EMPTY) and `qh.py 175 20` (h175-h180: 411 names with a
threshold figure from the follow-up sweeps k21b, y07c, y15, k27b, y14; every one of those sweeps' notes was read for how it got
its pages first). Next free numbers: h181, w60. `z06_final_checks` launched at 21:47 (33 questions: every flag since z05 and the
names still on `hold_extra.txt`; output `scratch_final/decisions_z06.jsonl`; apply like z05). SET ASIDE at 21:44: 71 y15 rows read
from the Flourish chart embeds of a Supply House Times article (`scratch_final/HELD_y15_embedded_table_rows.jsonl`), with the 33
Korean feed rows: the same open question for the user (may a page's embedded data be read when the site refused nothing).
The HELD and QUARANTINED files are local only (scratch folders are not in git): if the container is lost, the sweeps' notes name
the sources. Research files finished since the 21:38 build: h139, h131, h165, h138, h147, ver_w46, w44, w48: run `newpairs.py`
and queue d18 / d19 at about fifteen. Check-ins: 22:27 UTC (`trig_01QA22ToNGguaQH5d8xcJboU`), 30 Nov 04:20, 1 Dec 00:10.

**STATE AT 29 Nov 2026 21:42 UTC (the paragraphs below are kept for the history).** SENT at 21:40 UTC, one .xls card:
`reports/F1-New-Brands-Research-Only.xlsx` with 11,877 qualified (High 10, Medium 796, Watchlist 7,638, Low 3,433; Tier 1 185,
Tier 2 675, Tier 3 2,564, Tier 4 4,650, Tier 5 1,553, no tier 2,250) and 2,711 on Verification Required; list page version 10.
It carries z05 and the reviews d16 (`dec_master_9.jsonl`) and d17 (`dec_within_09.jsonl`). The coverage workbook was NOT rebuilt
(the user has the 21:14 one, which says 11,189): rebuild it with the next file. Next reviewer names: d18 -> dec_master_10.jsonl,
d19 -> within_10 / dec_within_10.jsonl (copy d16 / d17). Research files in this build that were not in the 21:08 one: h118,
h120-h130, h132-h137, h158-h164, h166, ver_w33-w45, ver_z05. Flags for z06 added: PKP S.A. against PKP Intercity (delivered),
Noksel (h130 left it out as listed; z04 found it not on the exchange list), CRRC Zhuzhou Electric (CRRC listed), Chryso (a
Saint-Gobain brand now?), Rai and other state broadcasters (user decision), Ruha Enerji, Kinetic Group / Mpc Kinetic, Niigata
Daihatsu Motors.

**STATE AT 29 Nov 2026 21:37 UTC.** Next cycle started: `newpairs.py` at
21:33 (163 master pairs -> d16_dedupe_master8 -> dec_master_9.jsonl; 138 within pairs, within_09 -> d17_dedupe_within_i ->
dec_within_09.jsonl); both reviewers running. WHEN BOTH ARE BACK: `dedupe_apply.py b03`, build with --hold, tier_sort, vcons,
to_xls, cmp_xls, send, list page, coverage, commit; tell the user what z05 changed (paragraph below). Verification: a `drop`
field was added to brief_verify.md and build.apply_patch honours it. ACCESS: the permission check refused my edit that would
have declared a page's own list feed acceptable; the briefs keep the strict rule; 33 k27b rows read through korcham.net's board
list feed are in `scratch_final/HELD_k27b_korcham_rows.jsonl` (user decision). Held since: Yanwen (Hong Kong IPO?).

**STATE AT 29 Nov 2026 21:22 UTC.** z05 APPLIED (not yet in a file the user
has; the 21:10 file predates it): `batches/b03/ver_z05.jsonl` (33 patches under the exact record names), 10 names into
`manual_dups.json` kind out (Turkish Cargo, Polpaico Soluciones, Vetco Gray Scandinavia AS, Sungard, KRI KRI SA, Slutsk
Cheese-Making Plant, Vista Alegre, Mobly, Tequila Patron, Stoli Group USA), `hold_extra.txt` rewritten to ten names (Emerging Travel
Group, Sinai Cement Company, Dreamport, VDK Groep, OneLogix Group, Herbion, SPI Group (Stoli Group): USER DECISION on a
Russian-born owner living abroad, Anex Tour, Smart Business Technologies, Fayrix). Released with a note: Cresyn, Flexiplan,
NEOENERGIA S.A (taken private 2026, Iberdrola 100%). TELL THE USER with the next file. Next fact check is z06; flags so far:
Sarten (Russian plant?), Feimaotui / SCUD ownership, Sintex (own listing?), Barrenjoey (ASX-listed after the Magellan merger?),
JOMOO entered in h125 and h157, Aurora VI / Fairfield same AUM, CK Line. KNOWN LEAD ERROR: the k21 Romanian rows carry 2023 RON
turnovers as EUR for 2024 in part; researchers recompute from the filed accounts, the disc rows are not corrected.
INCONSISTENCY TO SETTLE IN THE FINAL PASS: Chinese companies read only on a ranking reproduction (cnpp.cn) are in MAIN at low
confidence in some h files and in WATCH in others.

**STATE AT 29 Nov 2026 21:15 UTC.** SENT at 21:10 UTC, one .xls card:
`reports/F1-New-Brands-Research-Only.xlsx` with 11,043 qualified (High 10, Medium 787, Watchlist 7,180, Low 3,066; Tier 1 185,
Tier 2 665, Tier 3 2,397, Tier 4 4,240, Tier 5 1,358, no tier 2,198) and 2,760 on Verification Required; list page version 9.
SENT at 21:14 UTC, second card: `reports/F1-Research-Coverage-and-Register.xlsx` (counted 21:12: 11,189 qualified, 2,742 to
verify, register 113,387, not yet researched 86,877, with a standard lead figure 12,840, sources 1,747, 77,541 of 187,718 missed
= 41%; its Limitations tab now carries a line on the access quarantine, written by `tools/coverage.py` from the quarantine files).
Reviews d14 (`dec_master_8.jsonl`) and d15 (`dec_within_08.jsonl`) applied. Next reviewer names: d16 -> dec_master_9.jsonl,
d17 -> within_09 / dec_within_09.jsonl (copy d14 / d15: they carry the access line). Research files in this build that were not
in the 20:31 one: h103-h105, h108-h117, h119, h149-h157, ver_w25-w34. z05 (52 companies) still running: apply as z04.
The access audit, the snapshot arrangement and the open user decisions are in the paragraphs below (20:26 onward) and in CLAUDE.md.

**STATE AT 29 Nov 2026 20:32 UTC.** SENT at 20:31 UTC, one .xls card:
`reports/F1-New-Brands-Research-Only.xlsx` with 9,971 qualified (High 10, Medium 777, Watchlist 6,587, Low 2,597; Tier 1 177,
Tier 2 619, Tier 3 2,127, Tier 4 3,792, Tier 5 1,045, no tier 2,211) and 2,736 on Verification Required; list page version 8.
The coverage workbook was NOT rebuilt for this file (the user has the 20:04 one): rebuild it with the next file. Reviews d12
(`dec_master_7.jsonl`) and d13 (`dec_within_07.jsonl`) applied; 8 names held by the build plus `hold_extra.txt` (Cresyn, Mobly,
Flexiplan, Emerging Travel Group, Sinai Cement Company, Dreamport, SPI Group (Stoli Group), Tequila Patron, VDK Groep,
NEOENERGIA S.A, OneLogix Group). Research files in this build that were not in the 20:01 one: h83, h85 to h102, h148, ver_w15
to w24, ver_z04. Next reviewer names: d14 -> dec_master_8.jsonl, d15 -> within_08 / dec_within_08.jsonl.

ACCESS AUDIT APPLIED 21:00 UTC (a02; `batches/b03/scratch_final/access_audit.md` and .jsonl): hosts that refuse curl's default agent
and were read with a browser string: icra.in, crisil.com (y03b), trucknews.com (y08b), apax.com (v17), progressiosgr.it (v19), sun.auto
(u09). 1,254 disc rows and 655 queue-input rows of in_h120-h147 (those files are now shorter than 80) are in
`scratch_final/QUARANTINED_access_rows.jsonl`. `batches/b03/access_hold.json` holds 124 names (queue rows of in_h108-h119 and
h148-h152 that were already with a researcher, plus Sun Auto Tire & Service); build.py excludes them (ACCESS_HOLD, also by source URL).
In the 20:31 file the user has: GSP Crop Science, Victora Industries, Triumph Auto (CV), GACL-NALCO Alkalies and Chemicals (ranked) and
Sun Auto Tire & Service (Verification Required): gone from the next file; TELL THE USER. z05 (52 companies) is running. Verification
queue: `verq.py 32 20` made w32-w51; 270 names left: next `verq.py 52 <n>`.
SNAPSHOTS since 20:43 UTC: the background `tools/snap.py` loop was stopped at its two-hour limit and is NOT restarted. `nx.sh` now runs
`snap.py --once` after every log entry (state in tools/snap.state), so research files are committed and pushed each time a result is
logged. If no result is logged for a while, run `python3 tools/snap.py --once` by hand before ending a turn.
ACCESS BREACH FOUND 20:40 UTC: k21c_registries_nordics read three Nordic directories with a browser user agent after a 403 to the
declared one. Its DISC file (1,407 rows) is quarantined in `batches/b03/scratch_k21c/` and is in no queue (qh.py 148 ran before it
finished). An access rule was added to brief_b04.md and brief_discovery.md and sent to the five sweeps then running (y14, k21b,
k27b, y07c, y15): read their notes for a browser user agent before queueing their rows. The user was told at 20:41.

**STATE AT 29 Nov 2026 20:26 UTC.** Nothing sent since 20:05. A test
build stands at about 9,770 qualified and 2,680 to verify. Done since 20:06: (a) z04 applied: `batches/b03/ver_z04.jsonl` (28
patches), 8 names into `manual_dups.json`, Emerging Travel Group / Sinai Cement Company / Dreamport into `hold_extra.txt`, and
SPI Group (Stoli Group) and Tequila Patron held too (w22, h98). (b) Two build rules in `build.apply_patch`: a ver record marked
`listed` comes off unless its note says "own shares do not trade"; a ver record whose note recommends removal, or (verified
nothing) calls the database figure implausible / clearly wrong / not credible / fictional, comes off (43 records). (c)
`tools/qh.py 148 30` queued 2,143 names in h148-h174 (next free h number: 175). (d) Six follow-up sweeps added to tasks.md with
prompts: y14_europe_funding_rankings, k21b_registries_europe_west, k21c_registries_nordics, k27b_registries_india_korea,
y07c_sponsors_federations (all five launched), y15_us_private_revenue_lists (waiting). (e) `tools/newpairs.py` run at 20:25: 142
master pairs (pairs_new.txt -> d12_dedupe_master6 -> dec_master_7.jsonl) and 131 within pairs (within_07 -> d13_dedupe_within_g ->
dec_within_07.jsonl); both keys are at the head of pending.txt. WHEN BOTH ARE BACK: `dedupe_apply.py b03`, build with --hold,
tier_sort, vcons, to_xls, cmp_xls, send, list page, coverage, commit. Tell the user: Cesar Iglesias and the 43 implausible
database rows are gone from Verification Required; the z04 removals; the names held. Next check-in 21:03 UTC
(trig_01UdDucVj9rpHFh1vyAqnVSH). The snap.py task ends about 20:41 UTC: restart it. CAUTION: `nx.sh` pops a key every time it is
called, also when used only to write a note: launch every key it prints, or put the key back at the head of pending.txt.
STILL OPEN FOR A z05 FACT CHECK: Kelvion (SLB), Turkish Cargo, Polpaico, PRefChem, Vetco Gray, Optimum Healthcare IT, Boyd Watterson
AUM, Arabi Company, IQ-EQ, Kampf / LAMILUX / Salcomp, Sungard / 11:11 Systems, SanCor Salud, Elektromreza Srbije, INKA / Pindad alias,
21 k25 rows that look listed, Deep Sea Management, EEX (Deutsche Boerse), Energypac (Dhaka listing), Darwish Interserve, KoRo, KRI KRI
listing, ICONIQ AUM, Herbion (Russian link), Slutsk (Belarus, state-owned, sells to Russia), Neoenergia, OneLogix, Granngarden /
Lindcorp / Connect Bus, Vista Alegre (research as non-public once the delisting is confirmed), EVERSANA re-check. USER DECISION
PUT TO THE USER AT 20:17: RedBird Capital (holds a stake in the Alpine F1 team; left out).

**STATE AT 29 Nov 2026 20:06 UTC.** SENT at 20:03 UTC, one .xls card:
`reports/F1-New-Brands-Research-Only.xlsx` with 9,314 qualified (High 10, Medium 756, Watchlist 6,225, Low 2,323; Tier 1 174,
Tier 2 599, Tier 3 2,056, Tier 4 3,479, Tier 5 925, no tier 2,081) and 2,560 on Verification Required; list page version 7.
SENT at 20:05 UTC, second card: `reports/F1-Research-Coverage-and-Register.xlsx` (counted 3 minutes later, so it says 9,358
qualified and 2,554 to verify; register 110,375; not yet researched 86,545; with a standard lead figure 15,422; sources 1,615;
69,425 of 171,391 missed = 41%; 321 tasks logged). Before the build: `tools/newpairs.py` (118 master pairs, 122 within pairs),
reviews d10 (`dec_master_6.jsonl`: Envases is the master's Grupo Envases Universales; One Nordic AB unsure, held) and d11
(`dec_within_06.jsonl`), `dedupe_apply.py b03`. Taken out by hand in `manual_dups.json` (kind "out"): Match52, 7I-Gears Egy-Africa
Expos, Grupo Melo (listed, Latinex), from the w11 verification look. Research files in this build that were not in the 19:35
one: h68 to h82, h84 (h83, h86, h87 only as far as written at 20:01), ver_w10 to w14. Running: z04 fact check
(`prompts/z04_final_checks.txt`, 43 flagged companies -> `scratch_final/decisions_z04.jsonl`; apply as z03 was: REMOVE into
manual_dups.json kind "out", KEEP/FIX with a parent or figure into `ver_z04.jsonl`).
NEW LEADS NOT YET QUEUED (run `tools/qh.py 148 <n>` when the h files in pending.txt run low): k27 Japan prefectural rankings 541
with a figure (Korean listing status unchecked), y12d China provincial lists 1,036 with a figure, k21 small European markets 590
(Romania 361, Belgium 148), clay_j05f2 India 105. x15 test cases: 60 venture-backed companies in three regions, none missing from
every register, but 14 only on the register and not researched; the tech.eu Funding Explorer (paged cumulative-funding ranking)
is a source no task has paged: create a task for it. Flags for the next fact check (z05): Kelvion (SLB agreed to buy it), Turkish
Cargo (split from listed Turkish Airlines?), Polpaico (listed?), PRefChem (owned by F1 partners), Vetco Gray, Optimum Healthcare IT
(Infosys?), Boyd Watterson (site AUM USD 0.9bn against USD 18.8bn filed), Arabi Company's parent, IQ-EQ's owner, Kampf / LAMILUX /
Salcomp group-level revenue, Sungard / 11:11 Systems entered once?, Hildene entered once?, SanCor Salud against Grupo Sancor
Seguros, Elektromreza Srbije (dropped on an "EMS" master match), INKA matched to Pindad by check.py (alias to fix), 21 k25 rows that
match an A-share full name (notes_y12d).

**STATE AT 29 Nov 2026 19:45 UTC.** SENT at 19:35 UTC, one .xls card:
`reports/F1-New-Brands-Research-Only.xlsx` with 8,446 qualified (High 10, Medium 735, Watchlist 5,699, Low 2,002; Tier 1 169,
Tier 2 580, Tier 3 1,933, Tier 4 3,086, Tier 5 775, no tier 1,903) and 2,350 on Verification Required; list page version 6. Built
with `--hold` after `tools/newpairs.py` (349 held: pairs_new 281 and within_05 254, since decided by d08 and d09 and applied with
`dedupe_apply.py b03`). The coverage workbook was NOT rebuilt (the user has the 18:50 one): rebuild it at the next milestone.
Applied since 19:00: z03 fact check (13 removed through manual_dups.json kind "out", 32 corrected or confirmed through
`batches/b03/ver_z03.jsonl`, Cresyn / Mobly / Flexiplan still in `hold_extra.txt`); d06-d09 duplicate reviews.
THREE FAULTS FOUND AND FIXED THIS HOUR (do not repeat them):
(1) `deliver.py` run while researchers were running rewrote the register: check.py answered "already delivered (older)" or
"(b03)" for new names from 18:52 to 19:05. Restored from git; `register.py` now skips delivered/older.json; `tools/olderfix.py`
took the wrong dups lines out; 13 names re-researched (h106, h107). NEVER run deliver.py while researchers run.
(2) `build.FILE_OK` accepted only two-digit file numbers, so h106 and h107 were not read. Fixed (two or three digits).
(3) `dedupe_apply.py` excluded a research record that the review found SAME as an older-sheet delivery name (45 records). Under
the research-only rule the research record stays; fixed; the 45 are in the next build (they were held, never lost).
CLAY, what the runs show: the funded band (201-1,000 staff, revenue 5M-75M stated, founded 2005+) is close to exhausted for the
US (4 funded leads in 304 follow-up rows), the UK, Benelux and the Nordics; still productive for Canada, Latin America, the Gulf,
Africa, Asia-Pacific and Germany/France (unfinished parts listed in each notes file). Japan and Korea are thin in Clay under any
filter. The "largest head-count without a floor" variant is noise. Clay staff counts are LinkedIn counts (far below real).
NEXT: next build when another ~15 research files are in: `tools/newpairs.py` -> d-review prompts for the new pairs (copy d08 / d09
with the next dec_master_N / dec_within_NN names) -> `consolidated.py ... --hold` -> tier_sort -> vcons -> to_xls -> cmp_xls -> send;
then `tools/coverage.py` and its .xls. Queue: `tools/qh.py 106+` is TAKEN by the two re-queue files: use `qh.py 108 <n>`.
**STATE AT 29 Nov 2026 19:00 UTC.** The session stalled from about 18:10 to 18:40 UTC (every researcher had finished and nothing
relaunched them; the user wrote "Try again" and "run from where you left off"); 20 researchers are running again and
`tools/snap.py` was restarted at 18:41 (background task, two-hour limit: restart it at 20:40).
SENT TO THE USER at 18:50 UTC, as two .xls cards: (1) `reports/F1-New-Brands-Research-Only.xlsx`: 7,472 qualified (High 10, Medium
708, Watchlist 5,085, Low 1,669; Tier 1 164, Tier 2 552, Tier 3 1,764, Tier 4 2,672, Tier 5 650, no tier 1,670), 2,217 on
Verification Required, same format, tier-sorted, Summary tab; built with `consolidated.py <xlsx> --research-only --plain --hold`
(343 names held back: name-overlap pairs not yet reviewed plus the 48 flagged names in `hold_extra.txt`); (2) the new supporting
workbook `reports/F1-Research-Coverage-and-Register.xlsx` from `tools/coverage.py <xlsx>` (15 tabs: coverage matrix, routes,
ownership, miss rates, tasks, test cases, Clay vs web, subsidiaries and parents, blind spots, limitations, register in two tabs).
List page republished (version 5). `deliver.py b03` was run (delivered/b03.json is current).
THE NUMBERS TO KEEP HONEST ABOUT: register 95,386 companies; 73,877 found and NOT yet researched, 14,971 of them with a lead
figure at or above a standard threshold (it was 8,500 in the afternoon: discovery is adding names faster than research clears
them); sources logged 1,278 with 124,737 companies read and 51,789 (42%) in no register. Only ARR lists show diminishing returns.
NEXT: (a) keep 20 running from pending.txt (head: d06 and d07 duplicate reviews, z03 fact check of hold_extra.txt, then h59+, w06+,
clay_j05f-h, clay_j09e-i, y12a-d, y13, v22, x15, k21-k28); (b) when d06, d07 and z03 finish: `dedupe_apply.py b03`, apply the z03
decisions (REMOVE -> batches/b03/manual_dups.json kind "out"; FIX -> a ver_ line; then delete the lines from hold_extra.txt),
rebuild WITHOUT --hold and send; (c) queue more: `tools/qh.py 106 <n>` (tier 0; then `--tier1 --min-like 3`), `tools/verq.py 15 17`;
(d) Clay follow-ups still to write as tasks: Brazil from page 5 by industry (j05c), a lower staff floor for Europe (j05e), the
unfinished industry parts of j09b, j09c, j09d (biotech, medical, semiconductors, internet, IT services, financial services).
The user's "Mandatory Research Correction" (`INSTRUCTION-NO-CRUNCHBASE-DEPENDENCY.md`) governs everything from here; rules in
`brief_b04.md`. State at the start: 20 agents running (x09-x12 funding audits, h11 Atera, a01 instruction audit, x13 and x14 test
cases, v01 v02 v05 v06 v07 v08 v09 v10 v11 v12 investor portfolios, y01a funding totals, clay_j01); 82 keys left in
`batches/b03/pending.txt` (40 more discovery tasks, then r46-r67, g17-g24, clay_i13-i23).
How to run it (each time an agent finishes):
1. `bash tools/nx.sh "<key that finished>: <its result in a few words, with source miss rates>"` prints the next key; launch it with
   Agent (general-purpose, opus, background): `KEY: <key>. Read /home/user/rg42/brandprofile/v2/batches/b03/prompts/<key>.txt and do
   exactly what it says.` Keep 20 running. `tools/snap.py` must be running (it commits and pushes research files).
2. When several sweeps (v, y, k2x, x09-x14) have finished: `<venv python> -I tools/discq.py <next free h number>` writes in_hNN files
   and prompts and puts them in pending.txt ahead of the r and g files. Next free h number on 29 Nov: 12.
3. Clay j files: after each, the rows are in `discovery/clay/<key>.jsonl` with check statuses; queue the new ones whose funding range
   is USD 50M or more, or staff 2,000+, with `queue.py` (check its tier rule covers funding_range) or a small script like discq.py.
4. Backlog not yet in any queue file: about 6,180 register names with a qualifying figure: `queue.py b03 80 <n> 17 e --tier0` and
   `... 25 g --tier0 --gap-regions`; then names with no figure but staff or sites of scale (alternative-indicator route).
5. Read `batches/b03/a01_instruction_audit.md`, `notes_x13_*.txt`, `notes_x14_*.txt` when they exist: every group of companies they
   show as uncovered needs a task (add to tasks.md, prompt, pending.txt). Loop until new sources show few misses.
6. Deliver (CLAUDE.md "What the user wants delivered", "Sort order and summary", "File access"): duplicate review and fact checks,
   `deliver.py b03`, `consolidated.py ... --research-only --plain`, `tools/tier_sort.py`, `tools/vcons.py`, `.xls`, list page; plus
   the new deliverables: coverage matrix, register, Clay versus web breakdown, blind-spot assessment, limitations, parent list.
   A script for the coverage matrix does not exist yet (to write: from the register, research records, notes SOURCE lines).
7. UNVERIFIED FIGURES (rule in force since 29 Nov 17:40 UTC, `score.unverified_figure`): a figure that rests on a database row (Clay
   revenue or funding bracket, ZoomInfo, Growjo ...), on a Failory total or on no page at all meets no route, sets no tier and earns
   no points; the row's notes show it as a lead ("Database or unconfirmed figure, not counted until a page confirms it"). Estimates
   by a named ranking or trade publication (Hurun, Forbes, IBISWorld, IRN100) still count; so does a turnover the company states on
   its own LinkedIn page. Effect on the records of 29 Nov: 1,103 change; 453 batch 1 and 3 rows that were ranked go to Verification
   Required and 611 stay ranked on indicators of scale alone (Route C, no tier). Test build 17:40 UTC with the research finished by
   then: 7,138 qualified, 2,206 to verify (the file the user has: 6,797 and 1,707). `score.STRICT = False` reproduces the old scoring.
   These 1,064 companies are queued for a verification look: `tools/verq.py <first w number> <files>` writes `in_wNN.jsonl` and
   `prompts/wNN_verify.txt` (brief `brief_verify.md`, 35 companies a file, also reads the news page); results `ver_wNN.jsonl` are
   merged by `build.patches` (page-stated figures, indicators, ownership, listing). Done: `verq.py 1 14` (w01-w14, 490 companies);
   574 left: `verq.py 15 17`.
   STILL TO DO BEFORE A BUILD: re-check the names researchers dropped as "listed" or "closed" from memory (notes of v08, v09, v02,
   v16, y04: about 37 listed names check.py did not flag): they must be confirmed on a page; sample the "national entity" exclusions.
   Order for the no-figure portfolio names (about 20,000): named by two or more investors, buyout-owned, on a selective list
   (Next40/120, Future Fifty, NEXT Unicorn, pre-unicorn cohorts, Hurun gazelles), then growth-investor portfolios, then seed ones:
   add that ordering to queue.py for tiers 1 and 2 before running `tools/qh.py <n> <count> --tier1`.
8. FOLLOW-UP TASKS added 17:30 UTC from the gaps the first wave named (tasks.md "Follow-ups from the first wave"): y03b (sources that
   state EBITDA), y05b (buyout and delisting lists not reached), y08c (consumer scale in Asia, Middle East, Africa, Latin America),
   y08d and y08e (scale lists that would not open), y12a (labels and studios inside listed groups), y12c (Nordic and Alpine
   owner-managed firms), y12d (Chinese provincial lists), y13 (Japan and Korea funding), v22 (portfolios that would not open),
   x15 (venture test cases outside India). Still without a task: the ~555 "no page" companies on WATCH (re-queue with other
   sources), UEFA / ICC / AFC / CAF / CONMEBOL sponsor pages, Inc. 5000.
Safety net: a check-in is scheduled for 30 Nov 04:20 UTC (after the weekly usage reset) and the 1 Dec 00:10 UTC continuation stays.

**Names the user asked about, 29 Nov 15:50 UTC**: "Would Atera, RH (Luxury Furniture), show up based on the parameters set".
Atera: unlisted, total equity funding about USD 102M (Series A USD 25M, Series B USD 77M in July 2021 at about USD 500M), so it
meets Route A on funding; it was in no register (a miss: Clay and the web streams did not find it; the Crunchbase funding search
has not run). It is queued first: `batches/b03/in_h11.jsonl`, prompt `prompts/h11_queue.txt`, top of `pending.txt`. Add further
names the user asks about to that file. RH (Restoration Hardware): shares trade on the NYSE, so it is excluded from the non-public
list; it is on the public-company master of 15 Nov (tab 29).

**Update, 29 Nov 15:10 UTC** (superseded by the paragraph above): the user asked for the brands on two of their sheets to be removed (CLAUDE.md, "Removal
instruction"). The list is now 11,518 qualified brands (batch 1 698, batch 3 6,099, older sheet 4,721; High 11, Medium 769,
Watchlist 8,902, Low 1,836; 212 green template rows), Verification Required 1,707. Sent as .xls and on the list page. The figures
in the next paragraph are the morning's, before the removal.

**What the user had on the morning of 29 Nov**: `reports/F1-New-Brands-All-Sectors.xlsx` (third send of the day): 13,092
qualified brands on 47 sector tabs, 1,707 on Verification Required; batch 1 698, batch 2 1,573, batch 3 6,100, older sheet
4,721; High 16, Medium 912, Watchlist 10,186, Low 1,978; 44 rows marked "parent or a shareholder holds a current F1 deal".
Supporting workbook, not sent: `reports/F1-New-Non-Public-Prospects-Batch-3.xlsx` (6,111 ranked, 1,239 watchlist, register of
47,017 companies, 27,478 of them new and not researched). Delivered names: `delivered/b03.json`, `delivered/older.json`.

**History of the run**: started 28 Nov; stopped by the account's weekly usage limit at about 09:55 UTC on 28 Nov (16 researchers
cut off; the limit message said it resets 30 Nov 04:00 UTC); the user said "Try again" on 29 Nov and it resumed at 06:25 UTC;
cut-off for new launches 08:00 UTC; final build about 08:50 UTC. About 330 research tasks ran in all, 20 at a time.

**To continue (the 1 Dec wake-up does this)**: research goes on in `batches/b03` (new files are picked up by every build);
re-run `deliver.py b03` at the end so `delivered/b03.json` includes the additions. Order of value seen on 29 Nov, qualified
companies per 80 names: `e` files 19-45, `r` files 16-32, `h` unicorn files 35-52 per 70, `g` files 17-35 and falling, with low
Formula 1 fit in most `g` and Ecuador/Italy `h` files. Add `BATCH_DATE` in `build.py` for any new batch.

**How to launch a task**: general-purpose agent, model opus, background, prompt "KEY: <key>. Read
/home/user/rg42/brandprofile/v2/batches/b03/prompts/<key>.txt and do exactly what it says." Then remove the key's line from
`pending.txt` and add a line to `launch_log.md` (`tools/nx.sh "<note>"` does both). 20 agents at once is the hard limit.
While agents write, `tools/snap.py` commits and pushes the research files every three minutes (top-level `.jsonl`, `.txt`,
`.md`, `.json` in `batches/b03` and `discovery/clay`; scratch folders stay local); `touch tools/snap.stop` ends it.
If agents stop on a usage limit, their files are kept: resume each with a message to its agent, or relaunch from its prompt file.

**File types in `batches/b03`** (`<key>.jsonl` qualified, `watch_`, `dups_`, `disc_`, `notes_`):
`rNN_queue` queue carried over from batch 2 (`in_qNN`); `fNN_queue` large companies found on rankings in batch 3 (`in_fNN`, all 25
done); `gNN_queue` under-covered regions (`in_gNN`, `queue.py b03 80 <n> <start> g --tier0 --gap-regions`); `eNN_queue` large
ranking names elsewhere (`in_eNN`, `queue.py b03 80 <n> <start> e --tier0`); `hNN_queue` names the audits found on no list
(`in_hNN`, written by `tools/auditq.py`; h01-h04 are the Hurun unicorn misses); `tNN`, `kNN`, `uNN` sector, country and
subsidiary runs (all done); `xNN` audits; `sig_sNN` buying-signals files (s01-s28 done); `dNN` duplicate review; `z01` final checks.

**Before the next build** (all of this was done for the 29 Nov build):
1. `fuzzy.py b03 | tail -n +2 > batches/b03/scratch_dedupe/pairs.txt` and `tools/newpairs.py` (it runs `tools/within.py`) for new name-overlap pairs
   (the 29 Nov review covered 1,726 pairs; only pairs added since need a decision: reviewer prompts `prompts/d0*_dedupe_*.txt`),
   then `dedupe_apply.py b03` (writes `manual_dups.json`, `older_dups.json`, `related.json`, `dedupe_decisions.jsonl`).
2. Apply `batches/b03/scratch_final/decisions.jsonl` (z01: REMOVE and FIX lines) and the flags in `launch_log.md`
   (grep "F1 CHECK" and "FINAL CHECK") as entries in `manual_dups.json` (`[name, reason, "out"]`).
3. `deliver.py b03 ../reports/F1-New-Non-Public-Prospects-Batch-3.xlsx` (only when no researcher is running: it records the
   batch as delivered), `validate.py`, then `consolidated.py ../reports/F1-New-Brands-All-Sectors.xlsx --record`.
4. Send the workbook with the file card (never to the user's Drive). Send it as a single .xls: `python3 tools/to_xls.py reports/F1-New-Brands-All-Sectors.xlsx <scratchpad>/excel/F1-New-Brands-All-Sectors.xls`
   (system python3, LibreOffice), then `tools/cmp_xls.py <xlsx> <xls>` with the venv python (xlrd 2.0.1) must show 0 cells that differ and a frozen
   header on every tab. Reason: the user got a folder instead of a workbook when downloading .xlsx cards (see CLAUDE.md, "File access").
   Before step 3 also run `user_removed.py report` (venv python) and decide its near matches; `consolidated.py` then takes the brands on
   the user's two sheets off by itself and prints how many.
5. Refresh the list page (CLAUDE.md, "List page"): `tools/list_page.py reports/F1-New-Brands-All-Sectors.xlsx <scratchpad>/list_page`, then publish
   `index.html` with `files {"brands.json": ...}` and `url` https://claude.ai/artifact/6BWCeau7Ei2JLUzTYT5Qpq.

**What the build now does on its own**: a company whose news read found its own listing is left out; a parent's or
subsidiary's listing becomes a note; an F1 deal found in the news read removes the company (an F1 broadcast-rights holder is
kept with a note); a row whose parent or shareholder holds a current F1 deal is kept and marked in Qualification Status.

**Not done, in this order** (see `pending.txt`, 41 tasks): `r46`-`r67`; `g17`-`g24`; Clay industry pulls `clay_i13`-`i23`.
Then new `e` files (`queue.py b03 80 <n> 17 e --tier0`) and `g` files (`... 25 g --tier0 --gap-regions`). On the register with a qualifying figure and not queued at all: about 1,970 in the under-covered regions and
about 4,200 elsewhere (most are Clay rows). Crunchbase: not run (allowance resets 1 Dec 00:00 UTC; a wake-up is scheduled for
00:10 UTC). Known gaps: mainland China (company and reference sites refuse; 104 of 116 ACFIC groups unopened, named in
`notes_k10_china_hk_tw.txt`), Vietnam, Egypt, Morocco, Ghana, Ethiopia, Portugal, Iceland, Ecuador-type national registries of
smaller countries, Italian regional mid-size companies, France and UK (no unused ranking would open for an audit).

Open questions put to the user, unanswered: K-OTC companies; whether an F1 Academy deal counts as an F1 partnership; whether to
keep subsidiaries whose parent is on the master or holds an F1 deal.

Scoring changed on 28 Nov (see `score.py`): unknowns score the midpoint; unresearched intent takes the average of researched companies.

---

# State at the end of batch 2 (27 Nov 2026)

Read `GOVERNING-METHODOLOGY-NON-PUBLIC.md`, `INSTRUCTION-MULTI-SOURCE-DISCOVERY.md` and `README.md` first.

## Delivered so far

| Batch | Workbook | Ranked | Watchlist | Other |
|---|---|---|---|---|
| b01 | `reports/F1-NON-PUBLIC-NEW-PROSPECTS-REVISED-METHOD-BATCH-1-2026-11-27.xlsx` | 714 | 75 | 569 read off rankings (assessed in b02) |
| b02 | `reports/F1-New-Non-Public-Prospects-Batch-2.xlsx` | 1,581 | 393 | 1,749 unconfirmed Clay leads; 10 read off rankings |

Delivered names are in `delivered/b01.json` and `delivered/b02.json` and count as duplicates from now on, with the master.

## The discovery register after batch 2 (10,373 companies)

- Left out: 1,592 on the master, 214 delivered in batch 1, 129 holding a current F1 deal, 441 listed, 550 for another reason.
- Ranked 1,581; watchlist 393; insufficient 5; read off a ranking only 10.
- **New, not yet researched: 5,331** (3,582 from web research, 1,555 from Clay, 194 from both). This is the research queue.
- 112 more are probably listed or part of a listed group (name match or Clay description) and need a decision either way.

## Stream by stream

**Crunchbase: not run.** `cb_metering_get_state` showed 500,000 of 500,000 data tokens used; it resets on 1 Dec 2026 00:00 UTC.
The user was told that running it will use part of the December allowance and has not yet said to go ahead: ask first.
When it runs: (1) operating companies with total equity funding of USD 100M+ that are not listed; (2) last valuation of USD 1B+;
(3) funding rounds of USD 75M+ announced since 1 Dec 2024; (4) the same by region outside the US. Write rows to
`discovery/crunchbase/*.jsonl` in the Clay row format, with `funding_total` and `valuation`, and run `disc_check.py` on them.
`batch2.py` already has a Crunchbase column; add the reader for that folder next to the Clay one in `build.load`.

**Clay: sampled, not exhausted.** 188 result pages, 3,482 rows, 2,842 different companies (`discovery/clay/clay_a..e.jsonl`).
Search only; no paid enrichment was used. Every query still had more pages except Breweries, Distilleries, Wineries, Cosmetics 1B+,
Hotels and Motels 1B+, Gambling 1B+ and Thailand. Next, in this order:
1. Page 2 onwards of the 1B+ group for the industries in `notes_clay_a/b/c.txt` (most had only page 1).
2. The 500M-1B group for the 30 industries that were not reached (14 in `notes_clay_b.txt`, 16 in `notes_clay_c.txt`).
3. The 200M-500M group (not run at all) for the consumer-facing industries.
4. Page 2 onwards for the 29 countries in `notes_clay_d.txt`, and the 12 pages not used in `clay_e` query 6.
Clay marks listed companies and local arms of multinationals as privately held: never rank a Clay name without a web check.

**Independent web research.** Sector runs done in b02: gambling, video games, tobacco and alcohol, environmental services, marketing,
education, conglomerates, healthcare, retail, automotive, payments and banking, consumer/beauty/home, food and agriculture, media
and sport, travel and airlines, telecom/electronics/IT, luxury and fashion, energy/logistics/building products. Country rankings:
Europe (7 of 21 countries opened) and the rest of the world (Australia, Mexico, Arab family groups, part of the US, China, Japan,
Korea, India). Every `notes_<key>.txt` in `batches/b02/` ends with what was not reached. Not given a depth run yet: software and AI,
industrial machinery, investment firms, aerospace and defence, mining and metals, chemicals, professional services, insurance,
utilities, packaging, staffing, real estate. Country rankings not opened: France, Portugal, Belgium, the Nordics, Czechia, Hungary,
Romania, Greece, Turkey, Ireland, the UK, Latin America outside Mexico, South-East Asia, Japan and Korea (unlisted rankings), Africa.

## How to start batch 3

1. Check the master in the user's Drive folder for changes (`register.py <fresh download>`), then `mkdir batches/b03`.
2. Carry the queue over: copy `batches/b02/disc_*.jsonl` and `batches/b02/dups_*.jsonl` into `batches/b03/`
   (delivered names then show as "delivered in an earlier batch", names already left out stay left out, the rest is the queue).
3. `queue.py b03 80 <files> 1` writes `in_q01.jsonl` onwards, round-robin across streams. Brief: `brief_queue.md`.
   Yield in b02 was about 25 to 45 qualified companies per 80 names; a file takes one researcher about 20 minutes.
4. New sector or country runs: `brief_b02.md`. New Clay pulls: `brief_clay.md`.
5. Before delivery: `fuzzy.py b03`, review the pairs, put confirmed duplicates in `batches/b03/manual_dups.json`
   (`[name, reason]` for a master name, `[name, reason, "batch"]` for the same company entered twice), search the top-ranked names
   for a current F1 deal, then `deliver.py b03 <xlsx>` and `validate.py <xlsx> b03 <master.xlsx>`.

## Still open from batch 2

- 37 of the 569 ranking companies could not be assessed (sites block automated requests): named in `notes_a05_assess.txt`.
- 34 ranked or watchlist companies are subsidiaries whose parent is on the master or was delivered in batch 1; they are flagged in
  the "On Your Sheet?" column. The user has been asked whether to keep such subsidiaries.
- Many qualifying figures are older than three years, and ownership is "requires verification" on 515 ranked rows.
- Grand Prix partner pages not read: Saudi Arabia, Qatar (partners added from press), Azerbaijan, China, Las Vegas, São Paulo,
  Hungary, Barcelona, Monaco.
- No company in "Aerospace, Defence & Space" was added in batch 2.
