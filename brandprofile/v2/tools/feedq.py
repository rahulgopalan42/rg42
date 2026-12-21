"""feedq.py [--apply]      (venv python, -I; run from anywhere; safe to run again)
Acts on the a03 feed audit of 30 Nov 2026 (batches/b03/scratch_final/feed_audit.md). The access rule: public pages only; a refusal
is final for the site; a page's own data feed stays off limits until the user decides.

  class C  a list read by another route AFTER the site (or this session's permission check) had refused: thrown away.
           Discovery rows -> scratch_final/QUARANTINED_feed_rows.jsonl; their lines leave the queue input files that have not been
           launched; companies already researched on such a lead and found by no other route -> batches/b03/feed_hold.json (the
           build leaves them off every tab, with the reason).
  class B  a list read through the page's own data feed, nothing refused: set aside until the user decides.
           Discovery rows -> scratch_final/HELD_feed_rows.jsonl; their lines leave the queue input files not yet launched.
           Companies already researched stay (their research was done on ordinary pages); a figure whose source is the feed
           address counts for nothing (score.FEED_HOST).
Official open-data services (class A) and published site maps or RSS feeds of sites that did not refuse (class D) are untouched.
Without --apply it only reports."""
import collections, glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
from register import norm
import score as S
C_ADDR = re.compile(r'(?i)funding\.tech\.eu|vdata\.nikkei\.com|//(www\.)?inc\.com/(profile|inc5000)')   # feed addresses of sites that refused: class C wherever they appear
BD = os.path.join(H, 'batches', 'b03'); SF = os.path.join(BD, 'scratch_final')
SRC = [  # key, class, discovery files, pattern on the row's source, what was read
    ('warburg_wpjson', 'C', ['v17_pe_megafunds'], r'warburgpincus\.com', 'Warburg Pincus holdings list through wp-json after the list page answered 403'),
    ('hurun_api_v09', 'C', ['v09_china_hk_tw'], r'hurun\.net', 'Hurun ranking API through the page reader after the permission check refused a bulk download of it'),
    ('nikkei_datafiles', 'C', ['v10_japan_korea'], r'nikkei\.com', 'Nikkei NEXT Unicorn data files behind a pay wall'),
    ('techeu_api_x10', 'C', ['x10_audit_funding_europe_israel'], r'tech\.eu', 'tech.eu Funding Explorer API (the site challenges scripted requests; treated as refused)'),
    ('inc5000_listdata', 'C', ['y09_bootstrapped_champions'], r'//(www\.)?inc\.com', 'Inc. 5000 list data and profile pages (the site refuses automated requests)'),
    ('v07_fetch_after_403', 'C', ['v07_france_south_cee'], r'cathayinnovation\.com|unitedventures\.com|seaya\.vc', 'Cathay Innovation, United Ventures and Seaya portfolio pages read with the page reader after they answered 403 to curl (found 21 Dec; treated as refused, as tech.eu)'),
    ('sitemaps_v17', 'C', ['v17_pe_megafunds'], r'hf\.com|stonepoint\.com|vistaequitypartners\.com|ardian\.com', 'site maps of four firms whose pages answered 403 or a challenge'),
    ('radical_sitemap', 'C', ['v04_canada'], r'radical\.vc', 'Radical Ventures site map after the portfolio page answered 403'),
    ('battery_sitemap', 'C', ['v02_us_growth_pe_tech'], r'battery\.com', 'Battery Ventures site map after the portfolio page answered 403'),
    ('foodeng_flourish', 'B', ['x05_audit_industry_b', 'y08e_scale_industrial_rest'], r'flourish|foodengineeringmag', 'Food Engineering Top 100 chart embed'),
    ('cardealer_flourish', 'B', ['y08a_scale_consumer'], r'cardealermagazine', 'Car Dealer Magazine Top 100 chart embeds'),
    ('fortuneturkey_list', 'B', ['k24_turkey', 'y08c_scale_consumer_row'], r'fortuneturkey\.com', 'Fortune Türkiye 500 list endpoint'),
    ('forbes_api', 'B', ['k12_us_canada'], r'forbes\.com/(forbesapi|lists/largest-private)', 'Forbes largest private companies JSON'),
    ('kkr_json', 'B', ['u06_pe_portfolio'], r'kkr\.com', 'KKR portfolio search JSON'),
    ('permira_api', 'B', ['v17_pe_megafunds'], r'permira\.com', 'Permira portfolio API'),
    ('bcpartners_wpjson', 'B', ['v17_pe_megafunds'], r'bcpartners\.com', 'BC Partners wp-json list'),
    ('v02_wp_rest', 'B', ['v02_us_growth_pe_tech'], r'//(www\.)?k1\.com|insightpartners\.com|generalatlantic\.com', 'K1, Insight and General Atlantic WordPress REST lists'),
    ('m12_wpjson', 'B', ['v03_us_sector_funds'], r'm12\.vc', 'M12 wp-json list'),
    ('leitbetriebe_wpjson', 'B', ['y12c_owner_managed_nordic_alpine'], r'leitbetriebe\.at', 'Leitbetriebe Austria wp-json profiles'),
    ('bdc_ajax', 'B', ['v04_canada'], r'bdc\.ca', 'BDC Capital portfolio AJAX pages'),
    ('alteria_loadmore', 'B', ['v11_india'], r'alteriacapital', 'Alteria Capital load-more endpoint'),
    ('hongshan_api', 'B', ['v09_china_hk_tw'], r'hongshan\.com', 'HongShan site API'),
    ('sbi_xml', 'B', ['v10_japan_korea'], r'sbinvestment\.co\.jp', 'SBI Investment portfolio.xml'),
    ('hurun_json_k10', 'B', ['k10_china_hk_tw'], r'hurun\.net', 'Hurun China 500 JSON list'),
    ('hurun_list_x03', 'B', ['x03_audit_asia_mea'], r'hurun\.net', 'Hurun Global Unicorn Index list endpoint'),
    ('vnr500_listing', 'B', ['k25_registries_asia_a'], r'vnr500\.vn', 'VNR500 chart page data listing'),
    ('iso500_list_api', 'B', ['k24_registries_mea'], r'iso500\.org\.tr/\S*yil=', 'İSO 500 and Second 500 tables through the site list API (Default/GetList); found 30 Nov 08:10 after the h330 researcher flagged it'),
    ('iso500_table_service', 'B', ['y03b_ebitda_stated'], r'iso500\.org\.tr/\S*yil=', 'İSO 500 and Second 500 tables through the site table service (the rows cite each company page, which is an ordinary page)'),
    ('actis_wp_feed', 'B', ['v15_africa'], r'WordPress portfolio feed', 'Actis portfolio through a WordPress portfolio feed (the row source says so); found 30 Nov 09:05 after the h393 researcher flagged it'),
]
ANY = re.compile('|'.join('(?:%s)' % s[3] for s in SRC), re.I)
OUT = {'C': os.path.join(SF, 'QUARANTINED_feed_rows.jsonl'), 'B': os.path.join(SF, 'HELD_feed_rows.jsonl')}

def rows(fp):
    out = []
    if os.path.exists(fp):
        for l in open(fp, encoding='utf-8'):
            l = l.strip()
            if l.startswith('{'):
                try: out.append(json.loads(l))
                except Exception: pass
    return out

def main(apply):
    moved = collections.Counter(); names = {'B': {}, 'C': {}}            # class -> {norm name: source key}
    for cls, fp in OUT.items():                                          # rows set aside by an earlier run
        for d in rows(fp): names[cls].setdefault(norm(str(d.get('name') or '')), d.get('_set_aside'))
    add = {'B': [], 'C': []}; keep = {}
    for key, cls, files, rx, what in SRC:
        R = re.compile(rx, re.I)
        for f in files:
            fp = os.path.join(BD, 'disc_' + f + '.jsonl')
            if fp not in keep: keep[fp] = rows(fp)
            rest = []
            for d in keep[fp]:
                if R.search(str(d.get('source') or '')):
                    d2 = dict(d); d2.update({'_set_aside': key, '_class': cls, '_from': os.path.basename(fp), '_what': what}); add[cls].append(d2)
                    names[cls].setdefault(norm(str(d.get('name') or '')), key); moved[(cls, key)] += 1
                else: rest.append(d)
            keep[fp] = rest
    for fp in sorted(glob.glob(os.path.join(BD, 'disc_*.jsonl'))):        # any other sweep's row whose source is a feed address (score.FEED_HOST): the audit listed 50 sources, not every row
        if fp not in keep: keep[fp] = rows(fp)
        rest = []
        for d in keep[fp]:
            src = str(d.get('source') or ''); m = S.FEED_HOST.search(src)
            if m:
                cls = 'C' if C_ADDR.search(src) else 'B'; key = 'feed_address:' + re.sub(r'[^a-z0-9.]+', '_', m.group(0).lower())[:30]
                d2 = dict(d); d2.update({'_set_aside': key, '_class': cls, '_from': os.path.basename(fp), '_what': 'source is a feed address'}); add[cls].append(d2)
                names[cls].setdefault(norm(str(d.get('name') or '')), key); moved[(cls, key)] += 1
            else: rest.append(d)
        keep[fp] = rest
    clean = set()                                                        # names some other route found: a discovery row that stays, or a record in a sweep's or sector task's own files
    for fp in glob.glob(os.path.join(BD, 'disc_*.jsonl')):
        for d in (keep[fp] if fp in keep else rows(fp)): clean.add(norm(str(d.get('name') or '')))
    for fp in glob.glob(os.path.join(BD, '*.jsonl')):
        b = os.path.basename(fp)
        if re.match(r'^(in_|disc_|dups_|ver_|sig_|watch_h\d|h\d+_queue|watch_[rge]\d|[rge]\d+_queue)', b): continue
        for d in rows(fp): clean.add(norm(str(d.get('name') or '')))
    pend = {l.strip() for l in open(os.path.join(BD, 'pending.txt')) if l.strip()}
    cut = collections.Counter(); hold = []; inq = collections.Counter()
    for fp in sorted(glob.glob(os.path.join(BD, 'in_h*.jsonl'))):
        n = re.search(r'in_h(\d+)', fp).group(1); key = f'h{n}_queue'; L = rows(fp); rest = []; res = None
        for d in L:
            nm = norm(str(d.get('name') or '')); src = str(d.get('source') or '')
            cls = 'C' if nm in names['C'] else ('B' if nm in names['B'] else '')
            if not cls or not (ANY.search(src) or S.FEED_HOST.search(src)): rest.append(d); continue
            inq[cls] += 1
            if key in pend: cut[cls] += 1; continue                      # not launched yet: the line leaves the file
            rest.append(d)
            if cls == 'C' and nm not in clean:
                if res is None:
                    res = {}
                    for k in (key, 'watch_' + key):
                        for r in rows(os.path.join(BD, k + '.jsonl')): res[norm(str(r.get('name') or ''))] = k
                if nm in res: hold.append({'name': d.get('name'), 'key': names['C'][nm], 'class': 'C', 'from': os.path.basename(fp), 'file': res[nm], 'urls': []})
        if apply and key in pend and len(rest) != len(L):
            open(fp, 'w', encoding='utf-8').write(''.join(json.dumps(d, ensure_ascii=False) + '\n' for d in rest))
    if apply:
        for fp, L in keep.items():
            if any(a['_from'] == os.path.basename(fp) for c in add for a in add[c]):
                open(fp, 'w', encoding='utf-8').write(''.join(json.dumps(d, ensure_ascii=False) + '\n' for d in L))
        for cls in add:
            if add[cls]:
                with open(OUT[cls], 'a', encoding='utf-8') as f:
                    for d in add[cls]: f.write(json.dumps(d, ensure_ascii=False) + '\n')
        hp = os.path.join(BD, 'feed_hold.json'); old = json.load(open(hp, encoding='utf-8')) if os.path.exists(hp) else []
        have = {norm(str(r['name'])) for r in old}; old += [r for r in hold if norm(str(r['name'])) not in have]
        json.dump(old, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for (cls, key), n in sorted(moved.items()): print(f'{cls} {key:24} discovery rows set aside {n}')
    print('rows set aside now: C', sum(n for (c, _), n in moved.items() if c == 'C'), '| B', sum(n for (c, _), n in moved.items() if c == 'B'),
          '| names on file: C', len(names['C']), 'B', len(names['B']))
    print('queue input lines with such a lead: C', inq['C'], 'B', inq['B'], '| taken out of files not yet launched: C', cut['C'], 'B', cut['B'])
    print('researched on a class C lead and found by no other route (held from the list):', len(hold), '|', collections.Counter(h['key'] for h in hold).most_common())
    print('APPLIED' if apply else 'report only (add --apply)')

if __name__ == '__main__':
    main('--apply' in sys.argv)
