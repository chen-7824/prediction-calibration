"""Rebuild the 59 candidates from six raw event pages and the screening log.
Requires Python 3.11+. Use --export to save a separate CSV without overwriting the original.
"""
import argparse, csv, json
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter

ROOT = Path(__file__).resolve().parent
RAW, REP = ROOT/'data'/'raw', ROOT/'report'

def check(ok, message):
    if not ok:
        raise ValueError(message)

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def clean(s):
    # Repair UTF-8 text decoded as a single-byte encoding in older PowerShell downloads.
    for enc in ['latin1','cp1252']:
        try:
            return s.encode(enc).decode('utf-8')
        except UnicodeError:
            pass
    return s

def array(value):
    return json.loads(value) if isinstance(value,str) else value

def utc(t):
    return datetime.fromtimestamp(t,timezone.utc).strftime('%Y-%m-%d %H:%MZ')

# Translations used only to compare the original Chinese reference table.
LEGACY = {
    '\u4f53\u80b2': 'Sports',
    '\u9009\u4e3e': 'Elections',
    '\u7ecf\u6d4e\u7edf\u8ba1': 'Economic releases',
    '\u6210\u529f': 'Success',
    '\u590d\u6838\uff1a\u521d\u9009\u4e0e\u6700\u7ec8\u80dc\u9009\u65e5\u671f\u4e0d\u540c': 'Check the primary and general election dates separately.',
    '\u590d\u6838\uff1a\u5956\u9879\u5c5e2025\u5e74': 'Check the award year (2025).',
    '\u590d\u6838\uff1a\u7236\u4e8b\u4ef6\u7ed3\u675f\u65e5\u671f\u4e3a2026\u5e74\uff0c\u5408\u7ea6\u4e3a2025\u5e74\u8d5b\u4e8b': 'The parent event ends in 2026, but the competition took place in 2025.',
    '\u590d\u6838\uff1a\u8de8\u8d5b\u5b63\uff0c\u9700\u67e5\u63d0\u524d\u51fa\u5c40\u65f6\u95f4': 'Check for earlier elimination across seasons.',
    '\u590d\u6838\uff1a\u9996\u6b21\u51fa\u573a\u65f6\u70b9': 'Verify the time of the first appearance.',
    '\u5f85\u6838\u9a8c\u516c\u5f00\u65f6\u70b9\u53ca\u89c4\u5219': 'Verify the announcement time and settlement rules.',
    '\u6682\u505c\u7eb3\u5165\uff1a\u9898\u76ee\u5199\u5317\u5361\uff0c\u4e8b\u4ef6\u53ca\u6761\u6b3e\u5199\u5357\u5361': 'Hold for review. The question names North Carolina, but the event and rules name South Carolina.',
}

def rebuild():
    folders = [f.parent for f in RAW.rglob('page_0.json')]
    check(len(folders)==1,'Expected one set of event pages in data/raw')
    events = {}
    for offset in range(0,120,20):
        path = folders[0]/f'page_{offset}.json'
        page = json.loads(path.read_text(encoding='utf-8-sig'))
        check(len(page)==20, f'{path.name} must contain 20 events')
        for e in page:
            key = str(e['id'])
            check(key not in events, f'Duplicate event {key}')
            end = datetime.fromisoformat(e['endDate']).astimezone(timezone.utc)
            check(e['closed'] and (end.year,end.month)==(2026,6), f'Unexpected event status or end date {key}')
            events[key] = e
    notes = read(REP/'event_screening.csv')
    review = {r['event_id']:r for r in notes}
    check(len(notes)==len(review) and review.keys()==events.keys(),'Duplicate or mismatched event IDs in the screening log')
    counts = Counter()
    result = []
    for key in sorted(events,key=int):
        e, note = events[key], review[key]
        check(clean(e['title']).strip()==note['title'],f'Title mismatch for event {key}')
        pool = []
        for m in e['markets']:
            counts['total']+=1
            if not m['closed'] or m.get('umaResolutionStatus')!='resolved':
                counts['unresolved']+=1
                continue
            labels = array(m['outcomes'])
            if len(labels)!=2 or set(labels)!={'Yes','No'}:
                counts['other']+=1
                continue
            pool.append(m)
        counts['binary']+=len(pool)
        if note['decision']=='exclude':
            check(note['reason'].strip(),f'Missing exclusion reason for event {key}')
            continue
        check(note['decision']=='include' and note['category'] in ('Sports','Elections','Economic releases') and pool,f'Invalid category or empty candidate list for event {key}')
        counts['eligible']+=len(pool)
        # Select before checking prices. Never substitute another contract.
        m = min(pool,key=lambda x:str(x['id']))
        labels, tokens = array(m['outcomes']),array(m['clobTokenIds'])
        check(len(tokens)==2, f'Unexpected token count for event {key}')
        token = str(tokens[labels.index('Yes')])
        check(token.isdecimal(),f'Invalid token ID for event {key}')
        cache = f'data/raw/history_{token}.json'
        h = json.loads((ROOT/cache).read_text(encoding='utf-8-sig'))['history']
        times = [int(q['t']) for q in h]
        check(times and len(set(times))==len(times),f'Missing prices or duplicate timestamps for event {key}')
        result.append(dict(event_id=key,market_id=str(m['id']),yes_token_id=token,
            category=note['category'],question=clean(m['question']),event_end=e['endDate'],
            market_end=m.get('endDate',''),status='Success',points=str(len(times)),first_utc=utc(min(times)),
            last_utc=utc(max(times)),review=note['initial_review'],
            market_url='https://polymarket.com/event/'+e['slug'],source_hint=note['source_hint'],cache=cache))
    print('Parent events:',len(events),'Contracts:',counts['total'],'Unresolved:',counts['unresolved'],'Non-binary:',counts['other'])
    print('Resolved Yes/No:',counts['binary'],'Eligible:',counts['eligible'],'Candidates:',len(result))
    print(dict(Counter(x['category'] for x in result)))
    check([counts[k] for k in ('total','binary','eligible')]==[2378,2355,2013] and len(result)==59,'Unexpected sample counts for this batch')
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export',action='store_true')
    args=parser.parse_args()
    rows=rebuild()
    if args.export:
        dest=REP/'step23_candidates_rebuilt.csv'
        with dest.open('x',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        print('Saved to',dest)
    # Compare with the archived table only after rebuilding all records.
    old=REP/'step23_candidates.csv'
    if old.exists():
        expected=read(old)
        check(len(expected)==len(rows),'Reference row count differs')
        for a,b in zip(rows,expected):
            b = {k: LEGACY.get(v,v) if k in ('category','review','status') else v for k,v in b.items()}
            check(a==b, f"Event {a['event_id']} differs in fields {[k for k in set(a)|set(b) if a.get(k)!=b.get(k)]}")
        print('All 59 records and 15 fields match after translating legacy labels.')
    else:
        print('No reference table found. Comparison skipped.')
