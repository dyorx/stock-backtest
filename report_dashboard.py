"""Presentation-only renderer; reads calculated results without changing them."""
from pathlib import Path
from html import escape
import json
import pandas as pd
import plotly.graph_objects as go
from plotly.offline import get_plotlyjs

STRATEGIES = ['Top 1', 'Top 3', 'Top 5', 'SPY']
LABELS = dict(zip(STRATEGIES, ['1 stock each year', '3 stocks each year', '5 stocks each year', 'SPY: the market comparison']))
COLORS = ['#2563eb', '#7c3aed', '#0f766e', '#596579']
def money(x): return f'${x:,.2f}'
def signed_money(x): return ('+' if x >= 0 else '−') + money(abs(x))
def pct(x): return ('+' if x >= 0 else '−') + f'{abs(x):.1%}'
def change(x, text=None): return f'<span class="gain"' + ('>' if x >= 0 else ' style="color:var(--loss)">') + (text or pct(x)) + '</span>'

def extend_audit(root, sensitivity):
    marker = '\n## Dashboard methodology and references\n'
    path = root/'validation_report.md'
    base = path.read_text().split(marker)[0]
    refs = json.loads((root/'source_references.json').read_text())
    extra = marker+'\n'+(root/'report_methodology.md').read_text()+'\n## Rule sensitivities\n\n```csv\n'+sensitivity.to_csv(index=False)+'```\n\n## Source references\n\n'
    extra += '\n'.join(f'- [{r["title"]}]({r["url"]}): {r["fact"]}' for r in refs)
    extra += '\n\nThe file `data_sources.csv` records retrieval provenance and file hashes. Detailed trades, prices, contributions and validation logs remain in `outputs/` and `backtest_results.xlsx`. The dashboard uses these same calculated results; money is displayed to cents and returns to one decimal place. Stock profit examples use the five-stock portfolio only.\n'
    review = root/'audit_review.md'
    if review.exists():
        extra += '\n## Historical review of the original 2021–2025 run\n\nThe following review predates the 2026 extension; its counts and figures describe that original run.\n\n'+review.read_text()
    path.write_text(base+extra)

def render_report(root, summary, annual, daily, selected, gaps):
    by = summary.set_index('strategy')
    years = sorted(annual.year.unique())
    start_year, end_year = years[0], years[-1]
    as_of = pd.Timestamp(daily.index.max()).date().isoformat()
    partial = as_of < f'{end_year}-12-31'
    period = f'{start_year}–{end_year}' + (' YTD' if partial else '')
    ending = f'as of {as_of}'
    outperformed = annual.pivot(index='year', columns='strategy', values='return')
    all_beat = int(outperformed[['Top 1','Top 3','Top 5']].gt(outperformed.SPY, axis=0).all(axis=1).sum())
    trades = pd.read_csv(root/'outputs/trades.csv')
    contributions = pd.read_csv(root/'outputs/contributions.csv')
    companies = selected.drop_duplicates('ticker').set_index('ticker').company.to_dict()
    cards = ''
    for strategy in STRATEGIES:
        r = by.loc[strategy]; profit = r.final_value-r.start_value
        comparison = (f'{int(r.years_beating_SPY)} of {len(years)} periods beat SPY' if strategy != 'SPY' else 'SPY is the comparison baseline')
        cards += f'<article class="card"><h3>{LABELS[strategy]}</h3><p class="muted">Final value</p><div class="value">{money(r.final_value)}</div><p>{change(profit,signed_money(profit))} total profit<br>{change(r.total_return)} total return</p><p class="comparison">{comparison}</p></article>'
    fig = go.Figure()
    for strategy, color in zip(STRATEGIES,COLORS):
        v = daily[strategy].dropna()
        fig.add_trace(go.Scatter(x=v.index, y=v, name=LABELS[strategy].replace(' each year','').replace(': the market comparison',''), line=dict(color=color,width=2.8), hovertemplate='%{x|%b %d, %Y}<br>$%{y:,.2f}<extra>%{fullData.name}</extra>'))
    fig.update_layout(template='plotly_white',height=420,margin=dict(l=65,r=12,t=15,b=105),font=dict(family='Arial, sans-serif',size=14),yaxis=dict(tickprefix='$',tickformat=',.0f',title=None,fixedrange=True),xaxis=dict(fixedrange=True),hovermode='x unified',legend=dict(orientation='h',x=0,y=-.2,font=dict(size=13)),paper_bgcolor='white')
    chart = fig.to_html(full_html=False,include_plotlyjs=False,div_id='daily-chart',config={'responsive':True,'displayModeBar':False})
    yearly = ''
    for year in years:
        cells = ''
        year_results = annual[annual.year==year].set_index('strategy')
        best_return = year_results['return'].max()
        for strategy in STRATEGIES:
            a = annual[(annual.year==year)&(annual.strategy==strategy)].iloc[0]
            winner = a['return'] == best_return
            badge = '<span class="best-badge">Best this year</span>' if winner else ''
            cells += f'<td class="{"annual-best" if winner else ""}"><div class="annual-return">{change(a["return"])}</div><b>{money(a.end_value)}</b><br><small>{change(a.end_value-a.start_value,signed_money(a.end_value-a.start_value))} profit / loss</small>{badge}</td>' 
        yearly += f'<tr><th scope="row">{year}{' YTD' if partial and year==end_year else ''}</th>{cells}</tr>'
    stocks = ''
    for year in years:
        rows = ''
        for v in selected[selected.year==year].sort_values('rank').itertuples():
            t=trades[(trades.year==year)&(trades.strategy=='Top 5')&(trades.ticker==v.ticker)].iloc[0]
            rows += f'<tr class="stock-row" data-year="{year}" data-ticker="{escape(v.ticker)}"><th scope="row"><span class="rank">#{v.rank}</span> {escape(v.ticker)}<small>{escape(v.company)}</small><small>Rose {pct(v.previous_return)} the year before</small></th><td class="buy-price">{money(t.actual_buy_price_reconstructed)}<small>{escape(t.buy_date)}</small></td><td class="sell-price">{money(t.actual_sell_price_reconstructed)}<small>{escape(t.sell_date)}</small></td><td>{money(t.allocation)}</td><td>{change(t.profit,signed_money(t.profit))}<br><small>{change(v.investment_return)}</small></td><td>{money(t.proceeds)}</td></tr>'
        stocks += f'<details class="year-block" {"open" if year==start_year else ""}><summary>{year} purchases <span class="muted">— view 5 stocks</span></summary><div class="scroll"><table><thead><tr><th>Stock</th><th>January opening price</th><th>Closing valuation price</th><th>Invested</th><th>Profit / loss</th><th>End value</th></tr></thead><tbody>{rows}</tbody></table></div></details>'
    gains = contributions[contributions.strategy=='Top 5'].groupby('ticker').profit.sum().sort_values()
    highlights=''
    for ticker in list(gains.tail(2).index[::-1])+list(gains.head(2).index):
        profit=gains[ticker]
        highlights += f'<article class="card"><h3>{escape(companies[ticker])} <small>({ticker})</small></h3><div class="impact">{change(profit,signed_money(profit))}</div><p>{"Helped grow" if profit>=0 else "Reduced"} the five-stock portfolio.</p></article>'
    top1=contributions[contributions.strategy=='Top 1'].groupby('ticker').profit.sum().sort_values(ascending=False)
    leaders = ' and '.join(escape(companies.get(t, t)) for t in top1.index[:2])
    share=top1.iloc[:2].sum()/(by.loc['Top 1'].final_value-10000)
    content=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>What happened to $10,000? | {period} investment dashboard</title><style>
    :root{{--ink:#17263d;--muted:#56647a;--gain:#087547;--loss:#b32535}}*{{box-sizing:border-box}}body{{margin:0;background:#f3f6fa;color:var(--ink);font:18px/1.55 system-ui,sans-serif}}main{{max-width:1280px;padding:42px 28px;margin:auto}}h1{{font-size:clamp(29px,3.4vw,44px);line-height:1.18;max-width:1050px;margin:14px 0 22px}}h2{{font-size:29px;line-height:1.25;margin:0 0 16px}}h3{{font-size:19px;line-height:1.35;margin:0 0 12px}}p{{margin:12px 0}}section{{margin-top:42px}}.eyebrow{{font-size:14px;font-weight:700;color:var(--muted);letter-spacing:.08em;text-transform:uppercase}}.intro{{max-width:1000px}}.notice{{padding:18px 22px;border:1px solid #dfbd69;border-left:5px solid #c58c14;background:#fff5da;border-radius:12px;margin:24px 0}}.cards{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}}.card,.chart-wrap,.year-block{{background:#fff;border:1px solid #dce3ed;border-radius:14px;padding:22px;min-width:0}}.card p{{font-size:16px}}.value{{font-weight:750;font-size:clamp(24px,2.3vw,32px);letter-spacing:-.04em;white-space:nowrap}}.gain{{color:var(--gain);font-weight:650}}.muted,small{{color:var(--muted)}}small{{font-size:14px}}.annual-best{{background:#eaf4ff;box-shadow:inset 0 0 0 2px #2f69b2}}.annual-return{{font-size:23px;margin-bottom:5px}}.best-badge{{display:block;font-size:13px;font-weight:750;color:#174e90;margin-top:7px}}.comparison{{border-top:1px solid #e4e9f0;padding-top:14px}}summary{{cursor:pointer;font-weight:650;padding:6px 0;font-size:16px}}details ul{{padding-left:20px;font-size:15px}}details li{{margin:14px 0}}.scroll{{overflow-x:auto;border:1px solid #dce3ed;border-radius:12px;background:white}}table{{border-collapse:collapse;width:100%;font-size:17px;text-align:left}}th,td{{padding:16px;border-bottom:1px solid #e3e9f0;vertical-align:top}}thead th{{font-size:15px;background:#edf2f8}}tbody th{{font-weight:650}}td{{white-space:nowrap}}tr:last-child>*{{border-bottom:0}}td small,th small{{display:block;margin-top:3px}}.note{{font-size:16px;color:var(--muted);margin-top:14px}}.year-block{{padding:14px 20px;margin:12px 0}}.year-block summary{{font-size:21px}}.year-block .scroll{{margin:12px 0 6px}}.rank{{color:var(--muted);font-weight:500}}.impact{{font-size:26px;font-weight:700}}.takeaways{{padding-left:24px;max-width:1000px}}.takeaways li{{margin:18px 0}}a{{color:#1856ab}}.limits{{background:#fff5da;border:1px solid #dfbd69;border-radius:14px;padding:25px}}.limits p{{max-width:1040px}}.limits .note{{margin-bottom:0}}@media(max-width:1050px){{.cards{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}@media(max-width:600px){{body{{font-size:17px}}main{{padding:26px 16px}}h2{{font-size:25px}}section{{margin-top:32px}}.cards{{grid-template-columns:1fr}}.card{{padding:20px}}.value{{font-size:34px}}.chart-wrap{{padding:6px}}.year-block{{padding:12px}}th,td{{padding:12px;font-size:15px}}.scroll table{{min-width:640px}}.year-block table{{min-width:980px}}.notice,.limits{{padding:18px}}.year-block summary{{font-size:19px}}.year-block summary span{{font-size:15px}}}}
    </style><script>{get_plotlyjs()}</script></head><body><main><div class="eyebrow">A $10,000 investment story · {period}</div><h1>What would have happened if you invested $10,000 in the previous year's best-performing S&amp;P 500 stocks from {start_year} to {end_year}?</h1><div class="intro"><p>In this calculation, buying one past winner each year turned $10,000 into <b>{money(by.loc['Top 1'].final_value)}</b>. The market comparison reached <b>{money(by.loc['SPY'].final_value)}</b>. Those are striking results, but missing records mean they are provisional.</p><p>The S&amp;P 500 tracks about 500 large U.S. companies. Each January, these plans bought the previous year's best-performing stocks that we could rank. They kept those stocks until year-end (or the latest valuation date for the unfinished year), then used the whole balance to buy the next year's picks. Each plan started with $10,000. No extra money was added.</p><p><b>What is SPY?</b> It is a fund that follows the S&amp;P 500. It shows how a broad basket of big U.S. companies performed, so we can compare picking a few stocks with following the market.</p></div><div class="notice" role="note"><b>Results through {as_of}.</b> {"The final year is year-to-date; holdings are valued at the closing price, with no year-end sale yet. " if partial else ""}<b>Provisional results:</b> {len(gaps)} eligible stock-year records could not be ranked using the required full-year prices. Missing records may change the stocks selected and the results. Read the short limitations below.</div>
    <section id="big-picture"><h2>The Big Picture</h2><p>Four ways to invest the same starting $10,000. These are the amounts left {ending} for the available-data picks shown below.</p><div class="cards">{cards}</div><p class="note">A +50% gain means $10,000 became $15,000 — a $5,000 profit. The stock plans split their money equally when buying each January; their balances then changed with stock prices.</p></section>
    <section id="growth"><h2>How Your Money Grew</h2><div class="chart-wrap">{chart}</div><p class="note">All four lines start at $10,000. Higher means more money. Hover or tap the chart to see values; click a legend label to hide or show a line. The lines show each plan’s gains and falls over the displayed period.</p><p>The largest fall from an earlier high in the single-stock plan was {abs(by.loc['Top 1'].max_drawdown):.1%}. A balance of $100 at that high would have fallen to ${100*(1+by.loc['Top 1'].max_drawdown):.2f} before recovering. This measures daily closing values.</p></section>
    <section id="annual"><h2>Year-by-Year Results</h2><div class="scroll"><table><thead><tr><th>Year</th><th>1 stock</th><th>3 stocks</th><th>5 stocks</th><th>SPY</th></tr></thead><tbody>{yearly}</tbody></table></div><p class="note">Each cell shows the year's percentage gain or loss first, followed by the closing balance and dollar profit or loss. Blue highlights mark the highest percentage return each year. Later years start with the previous year's balance, so compare percentages when judging a single year. On a small screen, swipe the table sideways.</p><p>All three stock plans beat SPY in {all_beat} of the {len(years)} displayed periods.{' The final period is year-to-date.' if partial else ''}</p></section>
    <section id="stocks"><h2>Which Stocks Were Bought?</h2><p>Open a year to see the actual companies. The 1-stock plan bought #1. The 3-stock plan bought #1–#3. The 5-stock plan bought all five.</p><p class="note">Dollar amounts below show the <b>five-stock plan</b>: how much went into each company, its profit or loss, and its closing valuation. Percentages show each stock's return during the year it was held. “The year before” explains why it was selected. Prices show the reconstructed cost of one share on the valuation dates. WBD was acquired for $31.01666668 cash per share on October 6, 2026; its proceeds remain in cash thereafter. A stock split creates more shares, so the investment return may differ from the per-share price change. On a small screen, swipe each table sideways to see every column.</p>{stocks}</section>
    <section id="drivers"><h2>Winners and Losers</h2><p>These companies had the biggest positive and negative dollar effects on the five-stock plan.</p><div class="cards">{highlights}</div><p class="note">These profits and losses add up all years that the five-stock plan held each company. They use the actual amount invested that year; they are not equal-dollar comparisons. The final year includes unrealized gains or losses when shown as YTD.</p><p>The single-stock plan depended heavily on two winners: {leaders} supplied {share:.1%} of its total profit. An unusually strong company can make a huge difference when it is your only holding.</p></section>
    <section id="lessons"><h2>What We Learned</h2><ul class="takeaways"><li><b>Big gains can come with big falls.</b> The one-stock plan made the most money here, but temporarily lost {abs(by.loc['Top 1'].max_drawdown):.1%} from a previous high.</li><li><b>Last year's winner can become a loser.</b> Ford rose {pct(selected[(selected.year==2022)&(selected.ticker=='F')].iloc[0].previous_return)} before it was selected, then lost {abs(selected[(selected.year==2022)&(selected.ticker=='F')].iloc[0].investment_return):.1%} during 2022.</li><li><b>Five stocks do not always spread risk widely.</b> All five 2023 picks were energy companies. Owning several companies in the same industry can still leave you exposed to the same problems.</li><li><b>These results do not predict future returns.</b> A few exceptional winners drove much of the gain. Missing historical prices also leave the choice of stocks uncertain.</li></ul></section>
    <section id="limitations" class="limits"><h2>Important Limitations</h2><p><b>These results are provisional.</b> The {len(gaps)} missing records count company-and-year entries, which can include the same company in multiple years. Some companies did not have a full year of trading history. Others had older prices we could not verify. Missing companies were not treated as losers or given made-up returns.</p><p>The audit found that L Brands’ historical prices under its later name, Bath &amp; Body Works, would challenge the 2021 fifth-place pick. Its company split needs further verification before a replacement result can be calculated. Signature Bank’s missing older prices could also change the 2022 picks. These results describe the stocks shown here, rather than proving that we found every historical S&amp;P 500 winner.</p><p>The calculation leaves out dividends (cash payments from companies), trading costs and taxes. SPY follows the same sell-at-year-end and buy-again-in-January schedule as the stock plans, rather than being held continuously. Public membership records and some company changes also need further verification.</p><p class="note">Detailed methods, checks, missing records and sources: <a href="validation_report.md">validation_report.md</a>. Full calculations: <a href="backtest_results.xlsx">Excel workbook</a>.</p></section></main></body></html>'''
    (root/'backtest_report.html').write_text(content)
    # Main index.html is built by render_momentum.py; keep this legacy renderer isolated.

if __name__=='__main__':
    root=Path(__file__).resolve().parent; out=root/'outputs'
    read=lambda name: pd.read_csv(out/(name+'.csv'))
    daily=read('daily_portfolio_values'); daily.index=pd.to_datetime(daily.timestamp)
    render_report(root,read('summary'),read('annual_returns'),daily,read('stock_selections'),read('missing_records'))
    extend_audit(root,read('sensitivity'))
    print('Regenerated dashboard and audit from unchanged calculated CSVs.')
