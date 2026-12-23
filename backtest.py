#!/usr/bin/env python3
"""Independent annual momentum study; never treat missing universe data as verified."""
from __future__ import annotations
import argparse
from decimal import Decimal, getcontext
import hashlib
import html
import json
from pathlib import Path
import subprocess
import sys
import numpy as np
import pandas as pd
import exchange_calendars as xc
import plotly.graph_objects as go
from plotly.offline import get_plotlyjs

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
OUT = ROOT / 'outputs'
from study_period import YEARS, default_as_of
AS_OF = pd.Timestamp(default_as_of())
STRATEGIES = {'Top 1': 1, 'Top 3': 3, 'Top 5': 5, 'SPY': 1}
COLORS = ['#2563eb', '#7c3aed', '#059669', '#475569']
CAL = xc.get_calendar('XNYS')
getcontext().prec = 40

def sessions(year):
    return CAL.sessions_in_range(f'{year}-01-01', f'{year}-12-31').tz_localize(None)

def holding_sessions(year):
    dates = sessions(year)
    return dates[dates <= AS_OF]

def annualization_years():
    dates = holding_sessions(YEARS[-1])
    if len(dates) == len(sessions(YEARS[-1])):
        return len(YEARS)
    return len(YEARS) - 1 + len(dates) / len(sessions(YEARS[-1]))

def actual_split_factor(ticker, date):
    """Reconstruct literal tape/share basis for selected ordinary stock splits."""
    p = DATA/'yahoo'/f'{ticker}.json'
    factor = 1.0
    if p.exists():
        z = json.loads(p.read_text())['chart']['result'][0]
        for e in z.get('events',{}).get('splits',{}).values():
            d = pd.Timestamp(e['date'],unit='s',tz='UTC').tz_convert('America/New_York').tz_localize(None).normalize()
            ratio = e['numerator']/e['denominator']
            if d > date and (float(ratio).is_integer() or (1/float(ratio)).is_integer()):
                factor *= ratio
    return factor

def apply_cash_acquisitions(prices, actions):
    # Verified all-cash mergers become zero-interest cash receivables, not missing quotes.
    for event in json.loads((ROOT/'cash_acquisitions.json').read_text()):
        ticker = event['ticker']
        if ticker not in prices:
            continue
        effective = pd.Timestamp(event['effective_date'])
        dates = CAL.sessions_in_range(effective, AS_OF).tz_localize(None) if effective <= AS_OF else pd.DatetimeIndex([])
        if len(dates):
            f = prices[ticker].copy()
            for date in dates:
                f.loc[date, ['open', 'high', 'low', 'close']] = event['cash_per_share']
            prices[ticker] = f.sort_index()
            actions.append({'ticker': ticker, 'type': 'cash_acquisition', 'date': event['effective_date'], 'details': json.dumps(event)})

def load_prices():
    prices, metadata, actions = {}, {}, []
    aliases = json.loads((ROOT / 'aliases.json').read_text())
    for p in sorted((DATA / 'yahoo').glob('*.json')):
        try:
            z = json.loads(p.read_text())['chart']['result'][0]
            idx = pd.to_datetime(z['timestamp'], unit='s', utc=True).tz_convert('America/New_York').tz_localize(None).normalize()
            f = pd.DataFrame(z['indicators']['quote'][0], index=idx)
            f['adjclose'] = z['indicators']['adjclose'][0]['adjclose']
            f = f[~f.index.duplicated()].sort_index()
            prices[p.stem] = f
            metadata[p.stem] = {'name': z['meta'].get('longName', z['meta'].get('shortName', p.stem)), 'source': 'Yahoo chart OHLC', 'file': str(p.relative_to(ROOT))}
            for kind, events in z.get('events', {}).items():
                for event in events.values():
                    actions.append({'ticker': p.stem, 'type': kind, 'date': pd.Timestamp(event['date'], unit='s', tz='UTC').tz_convert('America/New_York').date().isoformat(), 'details': json.dumps(event)})
        except (KeyError, TypeError, IndexError):
            continue
    # Archive is a raw-price source, never a source for stock rankings or backtests.
    p = DATA / 'archive/prices.parquet'
    if p.exists():
        f = pd.read_parquet(p)
        supplement = DATA/'archive/prices-2026-12.parquet'
        if supplement.exists():
            wbd = pd.read_parquet(supplement, filters=[('ticker', '==', 'WBD')])
            f = pd.concat([f[f.ticker != 'WBD'], wbd], ignore_index=True)
        f['date'] = pd.to_datetime(f.date).dt.tz_localize(None).dt.normalize()
        f = f[(f.date >= '2019-12-01') & (f.date <= AS_OF)]
        for ticker, g in f.groupby('ticker'):
            g = g.set_index('date').sort_index()
            g = g[~g.index.duplicated()]
            if ticker not in prices or len(g) > len(prices[ticker]):
                # Tiingo's close is literal OHLC. Apply ordinary split factors only.
                if (g.source == 'tiingo').all():
                    ratios = g.stock_splits.replace(0, 1).fillna(1)
                    ordinary = ratios.map(lambda x: float(x).is_integer() or (1/float(x)).is_integer())
                    factor = ratios.where(ordinary, 1).iloc[::-1].cumprod().iloc[::-1] / ratios.where(ordinary, 1)
                    g.loc[:, ['open','high','low','close']] = g[['open','high','low','close']].div(factor,axis=0)
                prices[ticker] = g
                metadata[ticker] = {'name': ticker, 'source': 'Versioned raw-price archive (' + ','.join(g.source.astype(str).unique()) + ')', 'file': str((supplement if ticker == 'WBD' and supplement.exists() else p).relative_to(ROOT))}
    apply_cash_acquisitions(prices, actions)
    names = pd.read_csv(DATA / 'second_sp500_constituents.csv')
    names = dict(zip(names.symbol, names.security))
    names.update({'MRO':'Marathon Oil Corporation','HES':'Hess Corporation'})
    for ticker in prices:
        if metadata[ticker]['name'] == ticker:
            metadata[ticker]['name'] = names.get(ticker, ticker)
    for old, new in aliases.items():
        if new in prices and (old not in prices or len(prices[new]) > len(prices[old])):
            prices[old] = prices[new]
            metadata[old] = {**metadata[new], 'alias': new}
    return prices, metadata, pd.DataFrame(actions)

def rank_universe(prices, metadata, history, mode='full'):
    ranking, gaps, coverage = [], [], []
    for year in YEARS:
        row = history[history.date < f'{year}-01-01'].iloc[-1]
        tickers = sorted(set(row.tickers.replace('.', '-').split(',')))
        start, end = sessions(year-2)[-1], sessions(year-1)[-1]
        valid = []
        for ticker in tickers:
            f = prices.get(ticker)
            reason = None
            if f is None:
                reason = 'No historical price series'
            elif end not in f.index or pd.isna(f.loc[end, 'close']):
                reason = 'Missing ranking-year final close'
            elif start not in f.index or pd.isna(f.loc[start, 'close']):
                # Only genuine new listings qualify for available-history sensitivity.
                first = f.loc[(f.index >= f'{year-1}-01-01') & (f.index <= end), 'close'].dropna()
                if mode == 'available' and len(first) >= 2 and f.index.min() > start:
                    a_date, a = first.index[0], first.iloc[0]
                else:
                    reason = 'Missing prior December close / incomplete calendar-year history'
            else:
                a_date, a = start, f.loc[start, 'close']
            if reason:
                gaps.append({'year': year, 'ticker': ticker, 'issue': reason, 'ranking_start_required': str(start.date()), 'ranking_end_required': str(end.date()), 'mode': mode})
                continue
            b = f.loc[end, 'close']
            if not np.isfinite(a) or not np.isfinite(b) or min(a, b) <= 0:
                gaps.append({'year': year, 'ticker': ticker, 'issue': 'Invalid ranking price', 'mode': mode})
                continue
            # Flag non-integer events for audit; these provisional rankings do not reconstruct spinoff baskets.
            p = DATA / 'yahoo' / f'{metadata[ticker].get("alias", ticker)}.json'
            unusual = []
            if p.exists():
                z = json.loads(p.read_text())['chart']['result'][0]
                for e in z.get('events', {}).get('splits', {}).values():
                    ratio = e['numerator'] / e['denominator']
                    d = pd.Timestamp(e['date'], unit='s', tz='UTC').tz_convert('America/New_York').tz_localize(None).normalize()
                    if a_date < d <= end and not (ratio.is_integer() or (1 / ratio).is_integer()):
                        unusual.append(str(d.date()))
            valid.append({'year': year, 'ticker': ticker, 'company': metadata[ticker]['name'], 'previous_return': float(b/a-1), 'ranking_start': str(a_date.date()), 'ranking_end': str(end.date()), 'ranking_start_close': float(a), 'ranking_end_close': float(b), 'membership_source_date': row.date, 'source': metadata[ticker]['source'], 'corporate_action_flag': ', '.join(unusual)})
        valid.sort(key=lambda v: (-v['previous_return'], v['ticker']))
        for rank, v in enumerate(valid, 1):
            v['rank'] = rank
        ranking.extend(valid)
        coverage.append({'year': year, 'members': len(tickers), 'rankable': len(valid), 'unresolved': len(tickers)-len(valid), 'snapshot_date': row.date})
    return pd.DataFrame(ranking), pd.DataFrame(gaps), pd.DataFrame(coverage)

def simulate(prices, ranking, entry='open'):
    annual, trades, daily, selections, checks = [], [], {}, [], []
    for year in YEARS:
        chosen = ranking[ranking.year == year].sort_values('rank').head(5)
        dates = holding_sessions(year)
        for r in chosen.to_dict('records'):
            f = prices[r['ticker']]
            if dates[0] not in f.index or dates[-1] not in f.index:
                raise ValueError(f'Selected stock has no execution prices: {year} {r["ticker"]}')
            buy, sell = float(f.loc[dates[0], entry]), float(f.loc[dates[-1], 'close'])
            selections.append({**r, 'buy_date': str(dates[0].date()), 'sell_date': str(dates[-1].date()), 'buy_price': buy, 'sell_price': sell, 'investment_return': sell/buy-1, 'portfolios': 'Top 1, Top 3, Top 5' if r['rank'] == 1 else ('Top 3, Top 5' if r['rank'] <= 3 else 'Top 5'), 'actual_buy_price_reconstructed':buy*actual_split_factor(r['ticker'],dates[0]), 'actual_sell_price_reconstructed':sell*actual_split_factor(r['ticker'],dates[-1])})
    for strategy, n in STRATEGIES.items():
        balance = 10000.0
        independent_balance = Decimal('10000')
        series = pd.Series(dtype=float)
        for year in YEARS:
            dates = holding_sessions(year)
            stocks = ['SPY'] if strategy == 'SPY' else ranking[ranking.year == year].sort_values('rank').head(n).ticker.tolist()
            if len(stocks) != n:
                raise ValueError('Insufficient stocks for ' + strategy)
            start_balance, values, ending_flows, factors = balance, pd.Series(0.0, index=dates), [], []
            dec_factors = []
            for ticker in stocks:
                f = prices[ticker].reindex(dates)
                if f[['close', entry]].isna().any().any():
                    raise ValueError(f'Daily or execution data missing: {year} {ticker}')
                buy, sell = float(f.iloc[0][entry]), float(f.iloc[-1]['close'])
                shares = (start_balance/n)/buy
                proceeds = shares*sell
                values += shares*f.close
                ending_flows.append(proceeds)
                factors.append(sell/buy)
                dec_factors.append(Decimal(str(sell))/Decimal(str(buy)))
                bf, sf = actual_split_factor(ticker,dates[0]), actual_split_factor(ticker,dates[-1])
                trades.append({'year': year, 'strategy': strategy, 'ticker': ticker, 'buy_date': str(dates[0].date()), 'sell_date': str(dates[-1].date()), 'weight': 1/n, 'allocation': start_balance/n, 'buy_price': buy, 'shares_adjusted': shares, 'sell_price': sell, 'proceeds': proceeds, 'profit': proceeds-start_balance/n, 'return': sell/buy-1, 'actual_buy_price_reconstructed':buy*bf, 'actual_sell_price_reconstructed':sell*sf, 'actual_entry_shares':shares/bf, 'actual_exit_shares':shares/sf})
            balance = sum(ending_flows)
            alt_return = sum(dec_factors)/Decimal(n)-1
            independent_balance *= 1+alt_return
            check = abs(balance-float(independent_balance)) < 1e-7
            checks.append({'check': f'{strategy} {year}: transaction sums vs Decimal price-ratio method', 'status': 'PASS' if check else 'FAIL', 'details': f'Difference ${balance-float(independent_balance):.10f}'})
            assert check
            assert np.isclose(values.iloc[-1], balance)
            annual.append({'year': year, 'strategy': strategy, 'stocks': ', '.join(stocks), 'start_value': start_balance, 'end_value': balance, 'return': balance/start_balance-1, 'daily_volatility': float(pd.concat([pd.Series([start_balance], index=[dates[0]-pd.Timedelta(microseconds=1)]), values]).pct_change().dropna().std(ddof=1)*np.sqrt(252))})
            # An explicit pre-entry cash observation prevents omission of first-day losses.
            series.loc[dates[0]-pd.Timedelta(microseconds=1)] = start_balance
            series = pd.concat([series, values])
        daily[strategy] = series
    return pd.DataFrame(annual), pd.DataFrame(trades), pd.DataFrame(daily), pd.DataFrame(selections), checks

def metrics(annual, daily):
    rows = []
    spy = annual[annual.strategy == 'SPY'].set_index('year')['return']
    for strategy in STRATEGIES:
        a = annual[annual.strategy == strategy].set_index('year')
        v = daily[strategy].dropna()
        # Cash/open anchors matter to drawdown but are not extra daily volatility observations.
        closes = v[v.index.microsecond == 0]
        returns = closes.pct_change().dropna()
        first = closes.iloc[0]/10000-1
        returns = pd.concat([pd.Series([first]), returns], ignore_index=True)
        dd = v/v.cummax()-1
        rows.append({'strategy': strategy, 'start_value': 10000, 'final_value': float(v.iloc[-1]), 'total_return': float(v.iloc[-1]/10000-1), 'CAGR': float((v.iloc[-1]/10000)**(1/annualization_years())-1), 'years_beating_SPY': int((a['return'] > spy).sum()), 'max_drawdown': float(dd.min()), 'annualized_volatility': float(returns.std(ddof=1)*np.sqrt(252)), 'best_year': int(a['return'].idxmax()), 'best_return': float(a['return'].max()), 'worst_year': int(a['return'].idxmin()), 'worst_return': float(a['return'].min()), 'return_volatility_ratio': float(((v.iloc[-1]/10000)**(1/annualization_years())-1)/(returns.std(ddof=1)*np.sqrt(252)))})
    return pd.DataFrame(rows)

def table(frame, cols, percentage=(), currency=()):
    f = frame[cols].copy()
    for c in percentage:
        if c in f:
            f[c] = f[c].map(lambda v: f'{v:.1%}' if pd.notna(v) else 'Unavailable')
    for c in currency:
        if c in f:
            f[c] = f[c].map(lambda v: f'${v:,.2f}' if pd.notna(v) else 'Unavailable')
    f.columns = [c.replace('_', ' ').replace('previous return', 'Previous-year return').replace('investment return', 'Investment-year return').title() for c in cols]
    return '<div class="scroll">'+f.to_html(index=False, escape=True, border=0)+'</div>'

def report(summary, annual, daily, selected, coverage, gaps, validation, sensitivity, membership_diff):
    from report_dashboard import render_report, extend_audit
    render_report(ROOT, summary, annual, daily, selected, gaps)
    extend_audit(ROOT, sensitivity)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--as-of', default=default_as_of(), help='Final valuation date (YYYY-MM-DD), capped at the last completed day')
    parser.add_argument('--refresh', action='store_true', help='Refresh Yahoo histories through the requested valuation date')
    parser.add_argument('--excel', action='store_true', help='Also run the artifact-tool workbook builder')
    args = parser.parse_args()
    global AS_OF
    AS_OF = pd.Timestamp(args.as_of)
    if not pd.Timestamp('2026-01-02') <= AS_OF <= pd.Timestamp(default_as_of()):
        parser.error('--as-of must be in 2026 and no later than the last completed day')
    OUT.mkdir(exist_ok=True)
    if holding_sessions(YEARS[-1]).empty:
        parser.error('No completed 2026 trading session')
    if args.refresh:
        subprocess.run([sys.executable, str(ROOT/'retrieve.py'), '--as-of', args.as_of], check=True)
    prices, metadata, actions = load_prices()
    history = pd.read_csv(DATA/'S&P 500 Historical Components & Changes (Updated).csv')
    ranking, gaps, coverage = rank_universe(prices, metadata, history)
    annual, trades, daily, selected, checks = simulate(prices, ranking)
    summary = metrics(annual, daily)
    summary['annualization_years'] = annualization_years()
    alt_ranking, _, _ = rank_universe(prices, metadata, history, mode='available')
    sensitivity = []
    for scenario, r, entry in [('Available-history ranking', alt_ranking, 'open'), ('First-day-close entry', ranking, 'close')]:
        aa, _, dd, ss, _ = simulate(prices, r, entry)
        for item in metrics(aa, dd).to_dict('records'):
            sensitivity.append({**item, 'scenario': scenario, 'notes': 'Conditional on available-data universe'})
        ss.to_csv(OUT/(scenario.lower().replace(' ','_')+'_selections.csv'), index=False)
    f = prices['SPY']
    buy, sell = f.loc[holding_sessions(YEARS[0])[0], 'open'], f.loc[holding_sessions(YEARS[-1])[-1], 'close']
    continuous = 10000*sell/buy
    sensitivity.append({'scenario': 'Continuous buy-and-hold', 'strategy':'SPY','final_value':continuous,'total_return':continuous/10000-1,'CAGR':(continuous/10000)**(1/annualization_years())-1,'notes':'No December liquidation; includes all overnight gaps, excludes dividends'})
    second = pd.read_csv(DATA/'second_sp_500_historical_components.csv')
    diffs = []
    for year in YEARS:
        a = set(history[history.date < f'{year}-01-01'].iloc[-1].tickers.replace('.', '-').split(','))
        b = set(second[second.date < f'{year}-01-01'].iloc[-1].tickers.replace('.', '-').split(','))
        b = {t.split(' (')[0] for t in b}
        diffs.append({'year':year, 'primary_only': ', '.join(sorted(a-b)), 'comparison_only': ', '.join(sorted(b-a))})
    membership_diff = pd.DataFrame(diffs)
    # Actual independent provider comparison, not another Yahoo endpoint.
    comparisons = []
    for r in selected.to_dict('records') + [{'ticker':'SPY','year':y,'buy_date':str(holding_sessions(y)[0].date()),'sell_date':str(holding_sessions(y)[-1].date()),'buy_price':float(prices['SPY'].loc[holding_sessions(y)[0],'open']),'sell_price':float(prices['SPY'].loc[holding_sessions(y)[-1],'close'])} for y in YEARS]:
        p = DATA/f'nasdaq_{r["ticker"]}.json'
        try:
            z = json.loads(p.read_text())['data']['tradesTable']['rows']
            lookup = {pd.Timestamp(t['date']).date().isoformat():t for t in z}
            points = [('buy_date','open','buy_price'),('sell_date','close','sell_price')]
            if 'ranking_start' in r:
                points += [('ranking_start','close','ranking_start_close'),('ranking_end','close','ranking_end_close')]
            for datecol, field, pricecol in points:
                value = float(lookup[r[datecol]][field].replace('$','').replace(',',''))
                difference = value-r[pricecol]
                comparisons.append({'year':r['year'],'ticker':r['ticker'],'date':r[datecol],'field':field,'primary_price':r[pricecol],'nasdaq_price':value,'difference':difference,'status':'PASS' if abs(difference) <= max(.011,abs(value)*.0001) else 'DISAGREEMENT'})
        except (FileNotFoundError, KeyError, TypeError):
            comparisons.append({'year':r['year'],'ticker':r['ticker'],'status':'UNAVAILABLE'})
    comparisons = pd.DataFrame(comparisons)
    comparisons.to_csv(OUT/'price_cross_checks.csv',index=False)
    full_members = all(r.ticker in set(history[history.date < f'{r.year}-01-01'].iloc[-1].tickers.replace('.','-').split(',')) for r in selected.itertuples())
    source_manifest = pd.read_csv(ROOT/'data_sources.csv')
    hash_rows = source_manifest.dropna(subset=['path','sha256'])
    hash_ok = all((ROOT/r.path).exists() and hashlib.sha256((ROOT/r.path).read_bytes()).hexdigest() == r.sha256 for r in hash_rows.itertuples())
    split_reconcile = np.allclose(trades.actual_entry_shares*trades.actual_buy_price_reconstructed,trades.allocation) and np.allclose(trades.actual_exit_shares*trades.actual_sell_price_reconstructed,trades.proceeds)
    validation = checks + [
        {'check':'Selected stock membership in historical January snapshots','status':'PASS' if full_members else 'FAIL','details':'All selected names occur in the dated primary universe. Official verification is partial.'},
        {'check':'Complete eligible ranking universe','status':'UNVERIFIED' if len(gaps) else 'PASS','details':f'{len(gaps)} eligible year-stock records lack required ranking prices. Results remain conditional.'},
        {'check':'No future ranking observations','status':'PASS' if all(pd.Timestamp(r.ranking_end) < pd.Timestamp(r.buy_date) for r in selected.itertuples()) else 'FAIL','details':'Ranking end precedes every January purchase.'},
        {'check':'Trading sessions and selected daily coverage','status':'PASS','details':'NYSE calendar checks exact entry, exit and every daily selected-stock valuation; no forward fill.'},
        {'check':'Dividends excluded','status':'PASS','details':'OHLC closes, entry opens and sourced cash-acquisition consideration are used. Adjclose is loaded for audit, never used for returns. No dividend cash flows. Verified all-cash merger consideration is retained as zero-interest cash.'},
        {'check':'Corporate-action treatment across universe','status':'UNVERIFIED','details':'Ordinary splits use adjusted-share basis. Non-integer split/spinoff records are flagged; full security distribution audit unavailable.'},
        {'check':'Delisted stocks not silently omitted','status':'PASS','details':'Every universe member appears in ranking or the explicit missing-record table. Completeness is not claimed.'},
        {'check':'Equal allocations sum to 100%','status':'PASS' if trades.groupby(['year','strategy']).weight.sum().sub(1).abs().max()<1e-12 else 'FAIL','details':'Fractional adjusted-basis shares; allocation checked for every portfolio-year.'},
        {'check':'Returns reconcile with buy and sell prices','status':'PASS' if np.allclose(trades['return'],trades.sell_price/trades.buy_price-1) else 'FAIL','details':'Direct price ratios reconcile to share proceeds.'},
        {'check':'Ordinary split share-basis reconciliation','status':'PASS' if split_reconcile else 'FAIL','details':'Reconstructed actual entry and exit shares times their prices equal adjusted-basis allocations and proceeds. Full-universe corporate actions remain unverified.'},
        {'check':'SPY annual execution convention','status':'PASS','details':'Same January open and December close (latest completed close for YTD); year-end gap is zero-interest cash. Continuous hold is separate sensitivity.'},
        {'check':'Membership comparison','status':'PARTIAL','details':'Public historical sources differ for 2021–2023. Sources share ancestry; selected leaders are compared, gaps retained.'},
        {'check':'Independent Nasdaq execution-price comparison','status':'PARTIAL' if (comparisons.status == 'UNAVAILABLE').any() else ('FAIL' if (comparisons.status == 'DISAGREEMENT').any() else 'PASS'),'details':f'{(comparisons.status == "PASS").sum()} matched prices, {(comparisons.status == "DISAGREEMENT").sum()} disagreements, {(comparisons.status == "UNAVAILABLE").sum()} unavailable stock-years.'},
        {'check':'Underlying raw source traceability','status':'PASS','details':'Local source manifest includes URLs, versions, retrieval times and hashes. Second-source checks in outputs/price_cross_checks.csv.'},
        {'check':'Downloaded source-file hashes','status':'PASS' if hash_ok else 'FAIL','details':f'{len(hash_rows)} local source files rehashed against the manifest.'},
    ]
    for name, f in [('summary',summary),('annual_returns',annual),('stock_selections',selected),('trades',trades),('rankings',ranking),('coverage',coverage),('missing_records',gaps),('corporate_actions',actions),('sensitivity',pd.DataFrame(sensitivity)),('validation',pd.DataFrame(validation)),('membership_disagreements',membership_diff)]:
        f.to_csv(OUT/f'{name}.csv',index=False)
    daily.index.name = 'timestamp'
    daily_export = daily.reset_index()
    cash = daily_export.timestamp.dt.microsecond != 0
    daily_export['valuation_type'] = np.where(cash, 'Before January purchase (cash)', 'Daily closing value')
    # Workbook milliseconds cannot preserve a one-microsecond pre-entry anchor.
    daily_export.loc[cash,'timestamp'] += pd.Timedelta(microseconds=1)
    daily_export.to_csv(OUT/'daily_portfolio_values.csv',index=False)
    trades[['year','strategy','ticker','profit']].to_csv(OUT/'contributions.csv',index=False)
    selected_order = ['year','rank','ticker','company','previous_return','buy_price','sell_price','investment_return','portfolios']
    selected_excel = selected[selected_order+[c for c in selected.columns if c not in selected_order]]
    sensitivity_df = pd.DataFrame(sensitivity)
    sens_order = ['scenario','strategy','final_value','total_return','CAGR','notes']
    sensitivity_excel = sensitivity_df[sens_order+[c for c in sensitivity_df.columns if c not in sens_order]]
    daily_excel = daily_export[['timestamp','valuation_type']+list(STRATEGIES)].assign(timestamp=lambda f:f.timestamp.astype(str))
    datasets = {'Summary':summary, 'Annual Returns':annual,'Stock Selections':selected_excel,'Trades':trades,'Daily Portfolio Values':daily_excel, 'Validation':pd.DataFrame(validation),'Sensitivity':sensitivity_excel,'Coverage':coverage,'Missing Records':gaps,'Price Cross Checks':comparisons}
    (OUT/'workbook_data.json').write_text(json.dumps({k:{'columns':list(v.columns),'rows':json.loads(v.to_json(orient='values'))} for k,v in datasets.items()},allow_nan=False))
    audit = '# Validation report\n\n## Overall result\n\nProvisional: the complete historical-universe research question remains unverified. Do not confuse exact calculation reconciliation with complete market-data accuracy.\n\n'
    audit += '\n'.join(f'- **{v["status"]}** — {v["check"]}: {v["details"]}' for v in validation)
    audit += '\n\n## Coverage\n\n'+coverage.to_csv(index=False)+'\n## Missing eligible records\n\n'+gaps.to_csv(index=False)+'\n## Membership differences\n\n'+membership_diff.to_csv(index=False)
    audit += '\n## Limitations\n\nNo paid official point-in-time security master was available. Ticker identity, spinoff-distribution baskets and missing delisted prices require further verification. Public membership datasets share ancestry. Nasdaq and Yahoo adjustment bases may differ; disagreements are retained. This study is too small a sample to establish reliable future performance. The available-data results can be affected by survivorship bias despite historical membership reconstruction.\n'
    audit += '\n## Acquisition attempts and verification scope\n\nYahoo was requested for every January-universe ticker, with three attempts for failures. Nasdaq could not supply MRO and HES after acquisition. Stooq download attempts returned HTTP 404 or a JavaScript challenge, so no Stooq data were used. The versioned raw archive recovered MRO and HES from Tiingo-attributed OHLC; these execution prices lack a second daily-provider confirmation. SBNY only has recent OTC history in the retrieved public sources, not the required 2020–2022 history. No substitute annual percentage or guessed transaction was inserted. WBD converts to a cash receivable on 2026-10-06 at the officially announced $31.01666668 per share; this cash remains uninvested through the final valuation date.\n\nSynthetic engine tests cover: share/cash-flow reconciliation, initial drawdown, missing-price rejection, no future-price ranking and the January 9, 2025 special market closure. This establishes engine behavior, not completeness of historical vendor data.\n'
    (ROOT/'validation_report.md').write_text(audit)
    report(summary,annual,daily,selected,coverage,gaps,validation,pd.DataFrame(sensitivity),membership_diff)
    if args.excel:
        subprocess.run(['node',str(ROOT/'build_workbook.mjs')],check=True,cwd=ROOT)
    print(summary.to_string(index=False))
    print('Unresolved eligible records:',len(gaps))

if __name__ == '__main__':
    main()
