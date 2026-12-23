"""Independent Nasdaq checks of available selection-year price-return ratios.
No source disagreement is used to overwrite inputs or silently replace a selection.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json,hashlib,requests,pandas as pd
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs/momentum'

def main():
 d=json.loads((OUT/'dashboard_data.json').read_text());cache=ROOT/'data/momentum/nasdaq'/d['asOf'];cache.mkdir(parents=True,exist_ok=True)
 tickers=sorted({r['ticker'] for y in d['years'].values() for r in y['price']['ranked'][:10]}|{'SPY','QQQ'})
 sources=[]
 def fetch(t):
  asset='etf' if t in ['SPY','QQQ'] else 'stocks';url=f"https://api.nasdaq.com/api/quote/{t}/historical?assetclass={asset}&fromdate=2008-12-01&todate={d['asOf']}&limit=9999";path=cache/f'{t}.json'
  try:
   if not path.exists():
    r=requests.get(url,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json, text/plain, */*'},timeout=35);r.raise_for_status();path.write_bytes(r.content)
   z=json.loads(path.read_text());rows=z['data']['tradesTable']['rows'];lookup={pd.Timestamp(r['date']).date().isoformat():r for r in rows}
   return t,lookup,{'url':url,'path':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'retrieved_utc':datetime.fromtimestamp(path.stat().st_mtime,timezone.utc).isoformat()}
  except Exception as e:return t,{}, {'url':url,'ticker':t,'status':'unavailable','error':type(e).__name__}
 with ThreadPoolExecutor(max_workers=6) as pool:
  result=list(pool.map(fetch,tickers))
 lookup={t:rows for t,rows,_ in result};sources=[source for _,_,source in result]
 rows=[]
 for year,y in d['years'].items():
  for t,curve in y['price']['curves'].items():
   if curve.get('issue'):continue
   start,end=y['dates'][0],y['dates'][-1]
   record={'year':year,'ticker':t,'entry':start,'valuation':end,'primary_price_return':curve['values'][-1]-1}
   try:
    secondary=lookup[t];buy=float(secondary[start]['open'].replace('$','').replace(',',''));sell=float(secondary[end]['close'].replace('$','').replace(',',''))
    value=sell/buy-1;difference=value-record['primary_price_return']
    record.update(nasdaq_price_return=value,difference=difference,status='MATCH' if abs(difference)<.005 else 'DISAGREEMENT')
   except (KeyError,ValueError,ZeroDivisionError):record['status']='UNAVAILABLE'
   rows.append(record)
 frame=pd.DataFrame(rows);frame.to_csv(OUT/'independent_price_checks.csv',index=False)
 d['sourceChecks']=frame.status.value_counts().to_dict()
 (OUT/'dashboard_data.json').write_text(json.dumps(d,separators=(',',':'),allow_nan=False))
 p=ROOT/'momentum_sources.json';old=json.loads(p.read_text());old=[s for s in old if '/api/quote/' not in s.get('url','')];p.write_text(json.dumps(old+sources,indent=2)+'\n')
 print('Independent execution-ratio checks:',frame.status.value_counts().to_dict(),flush=True)
if __name__=='__main__':main()
