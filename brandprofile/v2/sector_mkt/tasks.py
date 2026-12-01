"""tasks.py: research assignments for the marketing and cloud-communications list (user request of 1 Dec 2026, 15:10 UTC: "TOP 100
MARKETING RELATED COMPANIES (CLOUD COMM, CPASS, ETC) DONT INCLUDE NAMES FROM THE LAST LIST SHARED"). Seven named companies per
researcher. Every name and hint was written from general knowledge and from what the project already holds: LEADS ONLY, the
researcher confirms everything on a page. No name on the computer networking workbook sent at 13:51 is here (exclude_names.json;
prep_mkt.py refuses one). Format: 'Name | hint; ...'. SEGMENTS are the kinds of company the list covers."""
SEGMENTS = ['CPaaS and Messaging', 'Cloud Phone and Contact Centre', 'Customer Engagement and Marketing Automation', 'CRM, Customer Data and Analytics',
            'Advertising Technology', 'Social, Content and Experience', 'Conversational AI and Customer Service', 'Ad Measurement and Insights',
            'Loyalty, Reviews and Partner Marketing', 'Sales Engagement, Events and Video']
T = {
 'm01_cpaas_majors': (0, 'Twilio | US, listed; Sinch | Sweden, listed; Infobip | Croatia, private; Bandwidth | US, listed; Vonage | US, subsidiary of Ericsson; Bird (formerly MessageBird) | Netherlands, private; Telnyx | US, private'),
 'm02_cpaas_mid': (0, 'Plivo | US, private; Syniverse | US, private; Mitto | Switzerland, private; CM.com | Netherlands, listed; LINK Mobility | Norway, listed; Kaleyra | subsidiary of Tata Communications; Telesign | US, subsidiary of Proximus'),
 'm03_cpaas_asia_mea': (0, "Tanla Platforms | India, listed; Route Mobile | India, listed; Gupshup | US and India, venture-backed; Exotel | India, venture-backed; Unifonic | Saudi Arabia, venture-backed; Clickatell | South Africa and US, private; Africa's Talking | Kenya, private"),
 'm04_cpaas_other': (0, 'Zenvia | Brazil, listed; Blip (formerly Take Blip) | Brazil, venture-backed; Soprano Design | Australia, private; tyntec | Germany, private; Cequens | Egypt, private; Netcore Cloud | India, private; Podium | US, venture-backed'),
 'm05_cloud_phone_majors': (1, 'RingCentral | US, listed; 8x8 | US, listed; Zoom | US, listed; Five9 | US, listed; NICE | Israel, listed; Genesys | US, private equity; Talkdesk | US, venture-backed'),
 'm06_cloud_phone_mid': (1, 'Dialpad | US, venture-backed; Aircall | France and US, venture-backed; Nextiva | US, private; GoTo | US, private equity; Intermedia Cloud Communications | US, private; Ooma | US, listed; Verint | US (reported taken private in 2025: confirm)'),
 'm07_contact_centre': (1, 'LivePerson | US, listed; Sprinklr | US, listed; Enghouse Systems | Canada, listed; Content Guru | UK, private; Puzzel | Norway, private; Calabrio | US, private equity; UJET | US, venture-backed'),
 'm08_cx_ai': (6, 'Sierra | US, venture-backed; Decagon | US, venture-backed; Cresta | US, venture-backed; Observe.AI | US, venture-backed; Uniphore | US and India, venture-backed; PolyAI | UK, venture-backed; Parloa | Germany, venture-backed'),
 'm09_cx_service': (6, 'Zendesk | US, private equity; Freshworks | US, listed; Intercom | US, venture-backed; Gorgias | US, venture-backed; Yellow.ai | venture-backed; Kore.ai | US, venture-backed; ASAPP | US, venture-backed'),
 'm10_engage_majors': (2, 'Braze | US, listed; Klaviyo | US, listed; HubSpot | US, listed; Iterable | US, venture-backed; Attentive | US, venture-backed; Bloomreach | US, venture-backed; Zeta Global | US, listed'),
 'm11_engage_mid': (2, 'MoEngage | India and US, venture-backed; CleverTap | venture-backed; Insider (Insider One) | Singapore and Turkey, venture-backed; Brevo | France, private equity; ActiveCampaign | US, venture-backed; Constant Contact | US, private equity; Customer.io | US, venture-backed'),
 'm12_engage_other': (2, 'OneSignal | US, venture-backed; Airship | US, venture-backed; Omnisend | Lithuania, private; Dotdigital | UK, listed; Marigold | US, private equity; Acoustic | US, private equity; Listrak | US, private'),
 'm13_engage_more': (2, 'Mailchimp | US, subsidiary of Intuit; Postscript | US, venture-backed; Yotpo | Israel and US, venture-backed; Optimove | Israel, private equity; Movable Ink | US, private equity; WebEngage | India, venture-backed; Emarsys | Austria, subsidiary of SAP (SAP is reported as a Formula 1 team partner: confirm)'),
 'm14_crm_analytics': (3, 'Pipedrive | Estonia and US, private equity; Zoho | India, private; monday.com | Israel, listed; Amplitude | US, listed; Mixpanel | US, venture-backed; Contentsquare | France, venture-backed; FullStory | US, venture-backed'),
 'm15_customer_data': (3, 'Tealium | US, venture-backed; Treasure Data | US, private; LiveRamp | US, listed; Hightouch | US, venture-backed; mParticle | US (reported bought by Rokt: confirm); BlueConic | US, private equity; Similarweb | Israel, listed'),
 'm16_experience': (5, 'Qualtrics | US, private equity; Medallia | US, private equity; SurveyMonkey | US, private equity; Typeform | Spain, venture-backed; Optimizely | US, private equity; Sitecore | US, private equity; Contentful | Germany, venture-backed'),
 'm17_content_seo': (5, 'Semrush | US (reported bought by Adobe: confirm); Canva | Australia, venture-backed; Yext | US, listed; Uberall | Germany, private equity; Bynder | Netherlands, private equity; Acquia | US, private equity; Contentstack | US, venture-backed'),
 'm18_social': (5, 'Sprout Social | US, listed; Hootsuite | Canada, private; Emplifi | US, private equity; Brandwatch (Cision) | UK, private equity; Meltwater | Norway and US, private equity; Later | Canada and US, private equity; CreatorIQ | US, venture-backed'),
 'm19_adtech_majors': (4, 'The Trade Desk | US, listed; AppLovin | US, listed; Criteo | France, listed; Taboola | US, listed; Teads (formerly Outbrain) | US, listed; Magnite | US, listed; PubMatic | US, listed'),
 'm20_measurement': (7, 'DoubleVerify | US, listed; Integral Ad Science | US (reported taken private: confirm); Nielsen | US, private equity; Comscore | US, listed; Kantar | UK, private equity; iSpot.tv | US, venture-backed; VideoAmp | US, venture-backed'),
 'm21_adtech_mobile': (4, 'InMobi | India and Singapore, private; Moloco | US, venture-backed; Liftoff | US, private equity; Digital Turbine | US, listed; AppsFlyer | Israel and US, venture-backed; Adjust | Germany, subsidiary of AppLovin; Branch | US, venture-backed'),
 'm22_adtech_private': (4, 'StackAdapt | Canada, private equity; Smartly | Finland, private equity; Mediaocean | US, private equity; Viant Technology | US, listed; Basis Technologies | US, private; Simpli.fi | US, private equity; MNTN | US (reported listed in 2025: confirm)'),
 'm23_adtech_europe': (4, 'Equativ | France, private equity; Adform | Denmark, private equity; Azerion | Netherlands, listed; Seedtag | Spain, private equity; Ogury | France, venture-backed; Perion Network | Israel, listed; Nexxen | Israel and US, listed'),
 'm24_adtech_supply': (4, 'Index Exchange | Canada, private; OpenX | US, private; TripleLift | US, private equity; Yahoo | US, private equity; Quantcast | US, private; MiQ | UK, private equity; FreeWheel | US, subsidiary of Comcast'),
 'm25_retail_loyalty': (8, 'Rokt | US and Australia (reported as a Formula 1 team partner: confirm); Fetch | US, venture-backed; dunnhumby | UK, subsidiary of Tesco; Comarch | Poland (reported taken private in 2025: confirm); Inmar Intelligence | US, private equity; Bazaarvoice | US, private equity; Trustpilot | Denmark and UK, listed'),
 'm26_reviews_partner': (8, 'Birdeye | US, venture-backed; Reputation | US, private equity; Talon.One | Germany, venture-backed; impact.com | US, private equity; Awin | Germany; Rakuten Advertising | subsidiary of Rakuten; Salsify | US, venture-backed'),
 'm27_sales_engagement': (9, 'ZoomInfo | US, listed; 6sense | US, venture-backed; Demandbase | US, venture-backed; Outreach | US, venture-backed; Salesloft | US, private equity; Gong | US, venture-backed; Cvent | US, private equity'),
 'm28_video_events': (9, 'Vimeo | US (reported bought by Bending Spoons: confirm); Wistia | US, private; ON24 | US, listed; Bitly | US, private equity; Linktree | Australia, venture-backed; Calendly | US, venture-backed; Bizzabo | US and Israel, venture-backed'),
 'm29_regional': (2, 'Sensors Data | China, venture-backed; LeadSquared | India, venture-backed; RD Station | Brazil, subsidiary of TOTVS; SALESmanago | Poland, private equity; Mapp | Germany and US, private equity; Act-On Software | US, private; SugarCRM | US, private equity'),
 'm30_cloud_phone_more': (1, 'Gamma Communications | UK, listed; NFON | Germany, listed; Dstny | Belgium, private equity; CallTower | US, private equity; BCM One | US, private equity; CallRail | US, private equity; Ozonetel | India'),
 'm31_ai_marketing': (5, 'Appier | Taiwan, listed in Tokyo; Jasper | US, venture-backed; Writer | US, venture-backed; Synthesia | UK, venture-backed; Typeface | US, venture-backed; HeyGen | US, venture-backed; Persado | US, venture-backed'),
 'm32_messaging_more': (0, 'IntelePeer | US, private; Monty Mobile | private; BICS | Belgium, subsidiary of Proximus; Comviva | India, subsidiary of Tech Mahindra; iBASIS | US, private; EZ Texting | US, private equity; Vibes | US, private'),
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
