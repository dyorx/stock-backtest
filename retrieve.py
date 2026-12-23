"""Public-source acquisition. No precomputed selections or performance inputs."""
from pathlib import Path
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import time
import argparse
from urllib.parse import quote
import requests
import pandas as pd

from study_period import YEARS, default_as_of
AS_OF = default_as_of()

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
PRICES = DATA / 'yahoo'
PRICES.mkdir(parents=True, exist_ok=True)
HEADERS = {'User-Agent': 'Mozilla/5.0'}

def fetch(url, path, refresh=False):
    if path.exists() and not refresh:
        return path.read_bytes()
    r = requests.get(url, headers=HEADERS, timeout=45)
    r.raise_for_status()
    path.write_bytes(r.content)
    return r.content

def memberships():
    rev = json.loads((DATA / 'membership_revision.json').read_text())
    hist = pd.read_csv(DATA / 'S&P 500 Historical Components & Changes (Updated).csv')
    snapshots = {}
    for year in YEARS:
        row = hist[hist.date < f'{year}-01-01'].iloc[-1]
        snapshots[year] = {'source_date': row.date, 'tickers': sorted(set(row.tickers.split(',')))}
    (DATA / 'january_membership.json').write_text(json.dumps(snapshots, indent=2))
    return snapshots

def static_sources():
    files = [
        ('fja05680/sp500','a2430f2af0c79ddf0748e91de11bdeb1616ab5a7','S&P 500 Historical Components & Changes (Updated).csv','S&P 500 Historical Components & Changes (Updated).csv'),
        ('fja05680/sp500','a2430f2af0c79ddf0748e91de11bdeb1616ab5a7','sp500_ticker_start_end.csv','sp500_ticker_start_end.csv'),
        ('hanshof/sp500_constituents','a91ef88fad5ace83bed1f3452f451247295bcd18','sp_500_historical_components.csv','second_sp_500_historical_components.csv'),
        ('hanshof/sp500_constituents','a91ef88fad5ace83bed1f3452f451247295bcd18','sp500_constituents.csv','second_sp500_constituents.csv'),
    ]
    for repo, sha, filename, target in files:
        fetch(f'https://raw.githubusercontent.com/{repo}/{sha}/{quote(filename)}',DATA/target)
    (DATA/'membership_revision.json').write_text(json.dumps({'repo':'fja05680/sp500','sha':files[0][1]}))
    (DATA/'archive').mkdir(exist_ok=True)
    fetch('https://github.com/Johnbrick123/sp500-data/releases/download/snapshot-2026-10/prices.parquet',DATA/'archive/prices.parquet')
    fetch('https://github.com/Johnbrick123/sp500-data/releases/download/snapshot-2026-12/prices.parquet',DATA/'archive/prices-2026-12.parquet')

def secondary():
    chosen = pd.read_csv(ROOT/'outputs/stock_selections.csv')
    for t in sorted(set(chosen.ticker) | {'SPY'}):
        asset = 'etf' if t == 'SPY' else 'stocks'
        u = f'https://api.nasdaq.com/api/quote/{t}/historical?assetclass={asset}&fromdate=2019-12-01&todate={AS_OF}&limit=5000'
        try:
            raw = fetch(u,DATA/f'nasdaq_{t}.json', refresh=True)
            obj = json.loads(raw)
            print(t,'available' if obj.get('data') else 'unavailable',flush=True)
        except Exception as e:
            print(t,type(e).__name__,flush=True)

def manifest():
    p = ROOT/'data_sources.csv'
    rows = pd.read_csv(p).to_dict('records') if p.exists() else []
    alias = DATA/'alias_sources.csv'
    if alias.exists():
        rows += pd.read_csv(alias).to_dict('records')
    refs = {
        'S&P 500 Historical Components & Changes (Updated).csv':'https://raw.githubusercontent.com/fja05680/sp500/a2430f2af0c79ddf0748e91de11bdeb1616ab5a7/S%26P%20500%20Historical%20Components%20%26%20Changes%20%28Updated%29.csv',
        'second_sp_500_historical_components.csv':'https://raw.githubusercontent.com/hanshof/sp500_constituents/a91ef88fad5ace83bed1f3452f451247295bcd18/sp_500_historical_components.csv',
        'second_sp500_constituents.csv':'https://raw.githubusercontent.com/hanshof/sp500_constituents/a91ef88fad5ace83bed1f3452f451247295bcd18/sp500_constituents.csv',
        'archive/prices.parquet':'https://github.com/Johnbrick123/sp500-data/releases/download/snapshot-2026-10/prices.parquet',
        'archive/prices-2026-12.parquet':'https://github.com/Johnbrick123/sp500-data/releases/download/snapshot-2026-12/prices.parquet',
    }
    for path in DATA.glob('nasdaq_*.json'):
        t = path.stem.removeprefix('nasdaq_')
        asset = 'etf' if t == 'SPY' else 'stocks'
        refs[path.name] = f'https://api.nasdaq.com/api/quote/{t}/historical?assetclass={asset}&fromdate=2019-12-01&todate={AS_OF}&limit=5000'
    for target,url in refs.items():
        path = DATA/target
        if path.exists():
            rows.append({'ticker':'source dataset','status':'downloaded','url':url,'path':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'retrieved_utc':dt.datetime.fromtimestamp(path.stat().st_mtime,dt.timezone.utc).isoformat()})
    for ref in json.loads((ROOT/'source_references.json').read_text()):
        rows.append({'ticker':ref['title'],'status':'reviewed source reference','url':ref['url'],'path':'source_references.json','notes':ref['fact'],'retrieved_utc':dt.datetime.now(dt.timezone.utc).isoformat()})
    frame = pd.DataFrame(rows).drop_duplicates(subset=['url'],keep='last')
    # A successful ETF endpoint supersedes the failed stock endpoint for SPY.
    # One cached file can only attest to the most recent recorded retrieval.
    cached = frame['path'].notna() & frame.sha256.notna()
    frame = pd.concat([frame[~cached],frame[cached].drop_duplicates(subset=['path'],keep='last')],ignore_index=True)
    frame.to_csv(p,index=False)

def yahoo(ticker):
    symbol = ticker.replace('.', '-')
    path = PRICES / f'{symbol}.json'
    period2 = int((pd.Timestamp(AS_OF, tz='America/New_York') + pd.Timedelta(days=1)).timestamp())
    url = f'https://query1.finance.yahoo.com/v8/finance/chart/{quote(symbol)}?period1=1575158400&period2={period2}&interval=1d&events=div%2Csplits%2CcapitalGains'
    last_error = ''
    for attempt in range(3):
        try:
            response = requests.get(url, headers=HEADERS, timeout=45)
            response.raise_for_status()
            raw = response.content
            obj = json.loads(raw)
            result = obj['chart']['result']
            if not result or not result[0].get('timestamp'):
                raise ValueError(str(obj['chart'].get('error')))
            path.write_bytes(raw)
            return {'ticker': ticker, 'symbol': symbol, 'status': 'downloaded', 'url': url,
                    'path': str(path.relative_to(ROOT)), 'sha256': hashlib.sha256(raw).hexdigest(),
                    'retrieved_utc': dt.datetime.fromtimestamp(path.stat().st_mtime, dt.timezone.utc).isoformat()}
        except Exception as e:
            last_error = str(e)
            if attempt < 2:
                time.sleep(1 + attempt)
    return {'ticker': ticker, 'symbol': symbol, 'status': 'missing', 'url': url, 'error': last_error}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--as-of', default=default_as_of())
    parser.add_argument('--secondary',action='store_true')
    parser.add_argument('--manifest',action='store_true')
    args = parser.parse_args()
    global AS_OF
    AS_OF = args.as_of
    if not '2026-01-02' <= AS_OF <= default_as_of():
        parser.error('--as-of must be in 2026 and no later than the last completed day')
    if args.manifest:
        manifest()
        return
    if args.secondary:
        secondary()
        manifest()
        return
    static_sources()
    snapshots = memberships()
    tickers = sorted(set(t for s in snapshots.values() for t in s['tickers']) | {'SPY'})
    rows = []
    with cf.ThreadPoolExecutor(max_workers=8) as pool:
        for i, row in enumerate(pool.map(yahoo, tickers), 1):
            rows.append(row)
            if i % 50 == 0:
                print(f'{i}/{len(tickers)} retrieved; missing {sum(r["status"] == "missing" for r in rows)}', flush=True)
    pd.DataFrame(rows).to_csv(ROOT / 'data_sources.csv', index=False)
    print('Missing:', [r['ticker'] for r in rows if r['status'] == 'missing'], flush=True)
    aliases = json.loads((ROOT/'aliases.json').read_text())
    pd.DataFrame([yahoo(t) for t in sorted(set(aliases.values()))]).to_csv(DATA/'alias_sources.csv',index=False)
    manifest()

if __name__ == '__main__':
    main()
