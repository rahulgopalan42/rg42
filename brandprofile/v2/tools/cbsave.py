"""Usage: cbsave.py <saved Crunchbase result .txt> <out .jsonl> <search label>      (system python)
Appends the rows of one saved cb_search_query result page to a jsonl file under discovery/crunchbase/ and prints the id to page
from. A page too large for the conversation is saved by the session under tool-results/; this reads all of it. Written 1 Dec 2026:
Crunchbase is used as a cross-check only (the user's fourth instruction), so the rows are leads to compare with the register, not
researched records. Row: name, website, permalink, uuid, url, status (operating / was_acquired / ipo / closed), equity_funding_usd_m
and, when the page carries them, valuation_usd_m, last_round_usd_m, last_round_type, last_funding_at, country, city, employees,
revenue_range, owner."""
import json, os, sys

def usd_m(x):
    v = (x or {}).get('value_usd') if isinstance(x, dict) else None
    return round(v / 1e6, 1) if isinstance(v, (int, float)) else None

def main(src, out, label):
    J = json.load(open(src, encoding='utf-8')); E = J.get('entities') or []
    seen = set()
    if os.path.exists(out):
        for l in open(out, encoding='utf-8'):
            if l.strip(): seen.add(json.loads(l)['uuid'])
    n = 0
    with open(out, 'a', encoding='utf-8') as f:
        for e in E:
            if e['uuid'] in seen: continue
            p = e.get('properties') or {}; idn = p.get('identifier') or {}
            loc = p.get('location_identifiers') or []
            r = {'name': e.get('value') or idn.get('value'), 'website': p.get('website_url') or '', 'permalink': idn.get('permalink') or '',
                 'uuid': e['uuid'], 'url': e.get('url') or '', 'status': p.get('status') or '', 'equity_funding_usd_m': usd_m(p.get('equity_funding_total')),
                 'search': label, 'request_id': J.get('request_id')}
            for k, src_k in (('valuation_usd_m', 'privco_valuation'), ('last_round_usd_m', 'last_equity_funding_total')):
                if src_k in p: r[k] = usd_m(p[src_k])
            for k, src_k in (('last_round_type', 'last_equity_funding_type'), ('last_funding_at', 'last_funding_at'), ('employees', 'num_employees_enum'), ('revenue_range', 'revenue_range')):
                if src_k in p: r[k] = p[src_k]
            if 'owner_identifier' in p: r['owner'] = (p['owner_identifier'] or {}).get('value')
            if 'rank_org' in p: r['cb_rank'] = p['rank_org']
            if 'category_groups' in p: r['industry_groups'] = [x.get('value') for x in (p['category_groups'] or [])]
            if loc:
                r['country'] = next((x.get('value') for x in loc if x.get('location_type') == 'country'), '')
                r['city'] = next((x.get('value') for x in loc if x.get('location_type') == 'city'), '')
            f.write(json.dumps(r, ensure_ascii=False) + '\n'); n += 1; seen.add(e['uuid'])
    last = E[-1] if E else None
    print('search count', J.get('count'), '| rows on this page', len(E), '| new rows written', n, '| file now', len(seen),
          '| last', (last or {}).get('value'), usd_m(((last or {}).get('properties') or {}).get('equity_funding_total')), '| after_id', (last or {}).get('uuid'))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
