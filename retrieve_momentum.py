"""Additional research inputs; never overwrites the original data cache."""
from pathlib import Path
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
import hashlib, json, requests, pandas as pd
from study_period import default_as_of
ROOT = Path(__file__).resolve().parent
DATA = ROOT/'data/momentum'
BASE = 'https://github.com/Johnbrick123/sp500-data/releases/download/snapshot-2026-12/'

def main():
    DATA.mkdir(parents=True, exist_ok=True)
    sources = []
    def fetch(url, path):
        if not path.exists():
            r=requests.get(url, headers={'User-Agent':'Mozilla/5.0'}, timeout=60)
            r.raise_for_status()
            if path.suffix=='.json':
                result=r.json()['chart']['result']
                if not result or not result[0].get('timestamp'): raise ValueError('No price observations')
            path.write_bytes(r.content)
        return {'url':url,'path':str(path.relative_to(ROOT)), 'sha256':hashlib.sha256(path.read_bytes()).hexdigest(), 'retrieved_utc':datetime.fromtimestamp(path.stat().st_mtime,timezone.utc).isoformat()}
    for name in ['members.parquet','membership_intervals.parquet','verification_report.txt','recycled_tickers.csv']:
        try: sources.append(fetch(BASE+name,DATA/name))
        except requests.HTTPError:
            if name!='verification_report.txt': raise
    archive=ROOT/'data/archive/prices-2026-12.parquet'
    sources.append(fetch(BASE+'prices.parquet',archive))
    # Freeze every refresh in its own dated directory.
    asof=default_as_of(); quotes=DATA/asof; quotes.mkdir(exist_ok=True)
    members=pd.read_parquet(DATA/'members.parquet')
    tickers=set(members[members.date==members.date.max()].ticker)|{'SPY','QQQ'}
    # Include current-year selections even when an issuer has since left the index.
    jan=members[members.date<pd.Timestamp('2026-01-01')];tickers |= set(jan[jan.date==jan.date.max()].ticker)
    period2=int((pd.Timestamp(asof,tz='America/New_York')+pd.Timedelta(days=1)).timestamp())
    def quote(t):
        url=f'https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1=1196467200&period2={period2}&interval=1d&events=div%2Csplits%2CcapitalGains'
        try: return fetch(url,quotes/f'{t}.json')
        except Exception as e: return {'ticker':t,'url':url,'status':'unavailable','error':str(e)}
    with ThreadPoolExecutor(max_workers=8) as pool:
        for n,row in enumerate(pool.map(quote,sorted(tickers)),1):
            sources.append(row)
            if n%100==0: print(f'{n}/{len(tickers)} quotes processed',flush=True)
    (ROOT/'momentum_sources.json').write_text(json.dumps(sources,indent=2)+'\n')
    print('Saved immutable additional inputs through',asof,flush=True)
if __name__=='__main__':main()
