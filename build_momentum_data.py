"""Build audited, compact research inputs. Original backtest/data files are read-only.

Archive adjusted prices provide a consistent split/distribution return chain. Ordinary
cash dividends are separated for price-only comparisons and the tax illustration.
"""
from pathlib import Path
import argparse, hashlib, json
import numpy as np
import pandas as pd
import exchange_calendars as xc
from study_period import default_as_of
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data/momentum'
OUT=ROOT/'outputs/momentum'
CAL=xc.get_calendar('XNYS',start='2007-01-01',end='2027-12-31')

def dates(year):return CAL.sessions_in_range(f'{year}-01-01',f'{year}-12-31').tz_localize(None)
def finite(value):return pd.notna(value) and np.isfinite(value) and value>0

def indices(frame):
    f=frame.sort_index().copy();f=f[~f.index.duplicated(keep='last')]
    adjusted=f.adj_close.astype(float)
    if not adjusted.map(finite).all():return None
    # Source-normalized daily total return and same-share-basis cash distributions.
    total=adjusted/adjusted.iloc[0]
    yields=(f.dividends.fillna(0).astype(float)/f.close.astype(float)).clip(lower=0)
    growth=total.pct_change().fillna(0).add(1)
    price=(growth/(1+yields)).cumprod()
    price/=price.iloc[0]
    return f.assign(price=price,total=total,dividend_yield=yields)

def quote_frame(path):
    try:
        z=json.loads(path.read_text())['chart']['result'][0]
        ix=pd.to_datetime(z['timestamp'],unit='s',utc=True).tz_convert('America/New_York').tz_localize(None).normalize()
        f=pd.DataFrame(z['indicators']['quote'][0],index=ix)
        f['adj_close']=z['indicators']['adjclose'][0]['adjclose'];f['dividends']=0.0
        for event in z.get('events',{}).get('dividends',{}).values():
            d=pd.Timestamp(event['date'],unit='s',tz='UTC').tz_convert('America/New_York').tz_localize(None).normalize()
            if d in f.index:f.loc[d,'dividends']=event['amount']
        # Reconstruct a total-return chain from split-adjusted close + cash dividend,
        # instead of mixing Yahoo's historical adjusted-close convention with the archive.
        f=f.dropna(subset=['close','open']);f['adj_close']=((f.close+f.dividends)/f.close.shift()).fillna(1).cumprod()
        f['source']='Yahoo chart (new dated cache)'
        return indices(f),z['meta'].get('longName',z['meta'].get('shortName',path.stem))
    except (KeyError,TypeError,IndexError,ValueError):return None,None

def build(asof):
    requested_asof=asof
    OUT.mkdir(parents=True,exist_ok=True)
    archive=ROOT/'data/archive/prices-2026-12.parquet'
    raw=pd.read_parquet(archive,filters=[('date','>=',pd.Timestamp('2008-12-01'))])
    raw['date']=pd.to_datetime(raw.date).dt.normalize()
    raw=raw[raw.date<=asof]
    prices={}
    for t,g in raw.groupby('ticker',sort=False):
        f=indices(g.set_index('date'))
        if f is not None:prices[t]=f
    constituents=pd.read_csv(ROOT/'data/second_sp500_constituents.csv')
    names=dict(zip(constituents.symbol,constituents.security))
    sectors=dict(zip(constituents.symbol,constituents['gics sector']))
    for ticker, metadata in json.loads((ROOT/'momentum_metadata.json').read_text()).items():
        sectors[ticker]=metadata['sector']
    # Stitch at a common observed session; never forward fill or scale mismatched tickers.
    for path in sorted((DATA/asof.date().isoformat()).glob('*.json')):
        fresh,name=quote_frame(path)
        if fresh is None:continue
        t=path.stem;names[t]=name
        if t not in prices:prices[t]=fresh;continue
        old=prices[t];common=old.index.intersection(fresh.index)
        if len(common)==0:continue
        anchor=common.max()
        tail=fresh[fresh.index>anchor].copy()
        for field in ['price','total']:tail[field]*=old.loc[anchor,field]/fresh.loc[anchor,field]
        prices[t]=pd.concat([old,tail]).sort_index()
    # Some endpoints include a dated row with null prices. Use the last completed
    # benchmark session and disclose the actual common cutoff instead of filling it.
    asof=min(asof,prices['SPY'].dropna(subset=['close']).index.max(),prices['QQQ'].dropna(subset=['close']).index.max())
    prices={t:f[f.index<=asof].copy() for t,f in prices.items()}
    events=json.loads((ROOT/'cash_acquisitions.json').read_text())+json.loads((ROOT/'momentum_corporate_actions.json').read_text())
    for e in events:
        t=e['ticker'];d=pd.Timestamp(e['effective_date'])
        if t not in prices or d>asof:continue
        f=prices[t];prior=f[f.index<d]
        if prior.empty:continue
        last=prior.iloc[-1];factor=e['cash_per_share']/last.close
        for day in CAL.sessions_in_range(d,asof).tz_localize(None):
            f.loc[day,['open','close','price','total','dividend_yield','source']]=[e['cash_per_share'],e['cash_per_share'],last.price*factor,last.total*factor,0,'Official cash acquisition receivable']
        prices[t]=f.sort_index()
    members=pd.read_parquet(DATA/'members.parquet');members['date']=pd.to_datetime(members.date)
    history=pd.read_csv(ROOT/'data/S&P 500 Historical Components & Changes (Updated).csv')
    aliases=json.loads((ROOT/'aliases.json').read_text())
    # Only continuous issuer renames; merger predecessors are never mapped to acquirer prices.
    aliases.update({'LB':'BBWI','FBHS':'FBIN','PEAK':'DOC','COG':'CTRA','HFC':'DINO','INFO':'INFO-202203'})
    def universe(year):
        prior=members[members.date<pd.Timestamp(f'{year}-01-01')]
        snap=prior.date.max()
        return snap,sorted(set(prior[prior.date==snap].ticker))
    def rank(year,mode,watch=False):
        snap,tickers=universe(year)
        first=dates(year-2)[-1];last=min(dates(year-1)[-1],asof)
        rankings=[];gaps=[]
        for t in tickers:
            f=prices.get(t);reason=None
            if f is None:reason='No issuer-specific price series'
            elif first not in f.index or last not in f.index:reason='Incomplete full-calendar ranking history (including new listings)'
            elif not finite(f.loc[first,mode]) or not finite(f.loc[last,mode]):reason='Invalid ranking endpoints'
            elif 'carried' in str(f.loc[first,'source']) or 'carried' in str(f.loc[last,'source']):reason='Ranking endpoint is an explicitly carried non-trade'
            if reason:gaps.append({'year':year,'ticker':t,'issue':reason});continue
            rankings.append({'ticker':t,'company':names.get(t,t),'sector':sectors.get(t,'Unknown / historical sector unavailable'),'return':float(f.loc[last,mode]/f.loc[first,mode]-1),'source':str(f.loc[last,'source']),'rankingStart':str(first.date()),'rankingEnd':str(last.date())})
        rankings.sort(key=lambda r:(-r['return'],r['ticker']))
        for n,r in enumerate(rankings,1):r['rank']=n
        market={}
        for t in ['SPY','QQQ']:
            f=prices.get(t)
            market[t]=float(f.loc[last,mode]/f.loc[first,mode]-1) if f is not None and first in f.index and last in f.index else None
        return rankings,gaps,market,str(snap.date()),len(tickers)
    def curve(t,year,mode,ds):
        f=prices.get(t)
        if f is None:return {'issue':'No price series'}
        g=f.reindex(ds)
        if g[['open','close',mode]].isna().any().any():return {'issue':f'{int(g[mode].isna().sum())} missing daily valuations or execution prices; no forward fill'}
        if not g[['open','close',mode]].map(finite).all().all():return {'issue':'Invalid or nonpositive execution price'}
        if 'carried' in str(g.iloc[0].source) or 'carried' in str(g.iloc[-1].source):return {'issue':'Entry or exit is a carried non-trade; execution not available'}
        entry=g.iloc[0][mode]*(g.iloc[0].open/g.iloc[0].close)
        v=g[mode]/entry
        g=g.copy()
        # A purchaser at the ex-date opening is not entitled to that day's distribution.
        g.loc[ds[0],'dividend_yield']=0.0
        result={'buyPrice':float(g.iloc[0].open),'valuationPrice':float(g.iloc[-1].close),'values':[round(float(x),10) for x in v], 'dividends':[round(float(x),10) for x in g.dividend_yield], 'start':str(ds[0].date()),'end':str(ds[-1].date()),'source':', '.join(sorted(set(g.source.astype(str)))),'carriedDays':int(g.source.astype(str).str.contains('carried').sum())}
        for e in events:
            if e['ticker']==t and ds[0]<=pd.Timestamp(e['effective_date'])<=ds[-1]:result['cashDate']=e['effective_date']
        return result
    result={'requestedAsOf':requested_asof.date().isoformat(),'asOf':asof.date().isoformat(),'years':{},'watchlist':{},'warnings':[
        'Conditional research results: public historical membership and corporate-action records are not a licensed security master.',
        'Missing ranking histories are listed, never assigned zero returns. Displayed leaders are the leaders of the rankable universe, not certified complete-universe winners.',
        'A selected stock with missing daily prices makes that strategy unavailable; no replacement, invented price, or silent cash substitution.',
        'Archive corporate-action and mixed-provider adjustments remain provisional. Carried non-trades cannot be entry/exit prices; carried daily marks are flagged.',
        'Sectors use the cached company metadata, not historical sector assignments. Unknown metadata is labeled explicitly.'
    ]}
    rows=[];coverage=[];diffs=[]
    for year in range(2010,2027):
        ds=dates(year);ds=ds[ds<=asof]
        if ds.empty:continue
        item={'dates':[str(d.date()) for d in ds],'fullSessions':len(dates(year)),'partial':ds[-1]<dates(year)[-1]}
        for mode in ['price','total']:
            ranked,gaps,market,snapshot,count=rank(year,mode)
            curves={t:curve(t,year,mode,ds) for t in set([r['ticker'] for r in ranked[:10]])|{'SPY','QQQ'}}
            item[mode]={'ranked':ranked,'gaps':gaps,'market':market,'curves':curves,'snapshot':snapshot,'members':count}
            coverage.append({'year':year,'mode':mode,'members':count,'rankable':len(ranked),'missing':len(gaps),'snapshot':snapshot})
            rows.extend([{**r,'year':year,'mode':mode} for r in ranked])
        original=history[history.date<f'{year}-01-01'].iloc[-1]
        archive_symbols=set(universe(year)[1]);other={aliases.get(t,t) for t in original.tickers.replace('.','-').split(',')}
        diffs.append({'year':year,'archive_only':','.join(sorted(archive_symbols-other)),'comparison_only':','.join(sorted(other-archive_symbols))})
        result['years'][str(year)]=item
    for mode in ['price','total']:
        ranked,gaps,market,snapshot,count=rank(2027,mode,True)
        result['watchlist'][mode]={'ranked':ranked[:10],'market':market,'gaps':gaps,'snapshot':snapshot,'members':count,'provisional':asof<dates(2026)[-1]}
    old=pd.read_csv(ROOT/'baseline-2021-2026/outputs/missing_records.csv')
    investigations=[]
    for row in old.to_dict('records'):
        symbol=aliases.get(row['ticker'],row['ticker']);f=prices.get(symbol)
        start,end=dates(row['year']-2)[-1],dates(row['year']-1)[-1]
        recovered=f is not None and start in f.index and end in f.index
        alternate=[t for t in prices if t.startswith(symbol+'-')]
        investigations.append({**row,'mapped_ticker':symbol,'status':'Recovered endpoints' if recovered else ('Unresolved issuer identity: '+','.join(alternate) if alternate else 'Incomplete full-year / unavailable'),'note':('Issuer rename; return chain still subject to corporate-action review' if symbol!=row['ticker'] else 'Dated archive series; no guessed return'),'source':str(f.loc[end,'source']) if recovered else ''})
    result['investigation']={'original':len(old),'recovered':sum(x['status']=='Recovered endpoints' for x in investigations),'unresolved':sum(x['status']!='Recovered endpoints' for x in investigations)}
    baseline=pd.read_csv(ROOT/'baseline-2021-2026/outputs/summary.csv')
    result['baseline']=baseline.to_dict('records')
    (OUT/'dashboard_data.json').write_text(json.dumps(result,separators=(',',':'),allow_nan=False))
    pd.DataFrame(rows).to_csv(OUT/'rankings.csv',index=False)
    pd.DataFrame(coverage).to_csv(OUT/'coverage.csv',index=False)
    pd.DataFrame(investigations).to_csv(OUT/'missing_record_investigation.csv',index=False)
    pd.DataFrame(diffs).to_csv(OUT/'membership_comparison.csv',index=False)
    pd.DataFrame([dict(row,mode=mode) for year in result['years'].values() for mode in ['price','total'] for row in year[mode]['gaps']]).to_csv(OUT/'missing_records.csv',index=False)
    print('Study data saved:',len(result['years']),'years;',result['investigation'],flush=True)
    print('Missing ranking records:',sum(len(y['price']['gaps']) for y in result['years'].values()),flush=True)
    for year in result['years']:
        bad={t:c['issue'] for t,c in result['years'][year]['total']['curves'].items() if 'issue' in c}
        if bad:print(year,'blocked selected/benchmark series:',bad,flush=True)
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--as-of',default=default_as_of());args=p.parse_args()
    asof=pd.Timestamp(args.as_of)
    if asof>pd.Timestamp(default_as_of()) or asof<pd.Timestamp('2026-01-02'):p.error('Choose a completed 2026 valuation date')
    build(asof)
