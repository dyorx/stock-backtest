# S&P 500 momentum research dashboard, 2010–2026

Live site: https://dyorx.github.io/stock-backtest/

Open `index.html` directly in a browser. It embeds Plotly, the research input snapshot and the same calculation engine used by the automated tests; it works offline. The original 2021–2026 report, outputs and workbook are preserved under `baseline-2021-2026/`. No original raw data cache was overwritten for this update.

## Strategies and controls

The dashboard retains Top 1, Top 3, Top 5 and the annually traded SPY benchmark, and adds Top 10, QQQ, Top 1 (10x Filter) and Top 3 (10x Filter). The multiplier is configurable; the default is 10. With a positive prior-year SPY return, a stock qualifies when its return is **greater than or equal to multiplier × SPY return**. This is a multiple of percentage returns, not a multiple of wealth factors. Top 3 filtered buys up to three qualifying stocks, not three compulsory positions.

Initial capital defaults to $10,000. Date range, multiplier, return convention, risk-free rate and three fallback rules are configurable:

- If prior-year SPY is zero or negative: hold cash, require an absolute stock return of at least 100%, or use original unfiltered momentum. “Skip” always holds cash and takes precedence over the no-qualifier fallback.
- If no stocks qualify: cash, SPY or QQQ.
- If fewer than three qualify: equal weight among qualifiers, keep each unfilled third in cash, or invest the unfilled thirds in SPY.

The selected rules appear beside the controls. Save a scenario for a direct comparison, or compare all 27 fallback combinations (54 rows across the two filtered strategies). Strategy visibility toggles, stock allocations, qualification thresholds, annual returns and the provisional 2027 watchlist recalculate from the same rules. Filter labels follow the selected multiplier.

## Available history and research status

**All results are provisional, conditional on the rankable historical universe.** The data covers selection and holding years 2010–2026. As of this build, the requested December 22, 2026 benchmark rows contain null OHLC values; all strategies stop at the last common completed benchmark session, **December 21, 2026**. No prices are forward filled. The site discloses both the requested and actual cutoff. 2026 is labeled YTD.

**2018–2026 is the earliest common selected-holding window for all eight strategies.** The default 2010–2026 view deliberately displays unavailable strategy chains where a selected holding cannot be valued through an acquisition. The common-window button finds the earliest available window for the current settings; it never silently changes dates or replaces a holding.

Remaining selected-holding blockers include Qwest (`Q-201103`, 2011), El Paso (`EP-201205`, 2012), predecessor Allergan (`AGN-201503`, 2015), and Spectra Energy (`SE-201702`, 2017). Their stock, cash or warrant consideration needs a verified successor-position chain. Neither an acquirer ticker nor the predecessor's last price is substituted. Thus some 2010–2026 strategy outcomes are unavailable; this is not a flat return or evidence of underperformance.

Of the previous **47 missing stock-year records, 26 ranking endpoint pairs were recovered and 21 remain incomplete or need issuer verification**. Recovered endpoints are not a certification of corporate-action correctness. Some remaining records reflect insufficient full-calendar listing history. The new primary dated universe has **43 incomplete ranking records across 2010–2026**; that population differs from the original 47. See the per-year coverage and investigation files. Missing ranking records can change the true winners and qualification counts, even when every displayed selected holding has complete prices.

## Membership, rankings and execution

The primary universe is the latest dated membership snapshot strictly before January 1 of each investment year, from the pinned December archive. The previous membership dataset is retained as a comparison; differences are exported rather than suppressed. No present-day membership list substitutes for an old universe. Names and sectors are display metadata from the cached constituent list and quote metadata; sectors are not point-in-time sector classifications. Unknown metadata is explicitly labeled. `momentum_metadata.json` supplies sourced S&P sector announcements for Sandisk, Okta and Bloom Energy in the 2027 watchlist.

Full-year ranking uses the preceding calendar year's final trading-session return relative to the earlier December's final trading session. A stock joining the index during the selection year can receive its full-year price history. New listings lacking the earlier December endpoint are excluded from the primary rankable universe and recorded as incomplete. Sort descending by return, breaking ties by ticker. No future holding-year prices enter the ranking.

Buy at the first NYSE session's open; value at daily closes and sell at the last session's close for completed years. YTD holdings remain marked to market unless hypothetical liquidation is requested for the tax scenario. Equal weights are set only at entry, then drift. Fractional shares, annual reinvestment of the portfolio balance, zero-yield cash, no deposits, no leverage, no options, no fees or slippage. SPY and QQQ follow the same annual entry/exit convention, rather than continuous buy-and-hold.

Every required selected-stock close and execution price must exist. Missing selected prices block that strategy chain, with ticker and year shown. Missing ranking observations are listed separately. The NYSE calendar includes the January 9, 2025 closure. Source-designated carried non-trades cannot be entry or exit executions; interior carried marks are counted in coverage and can understate measured volatility.

## Price adjustment and corporate actions

**Total return is the default.** It uses the versioned archive's split/distribution-adjusted `adj_close` chain, not mixed unadjusted OHLC return ratios. The source notes that Yahoo closes are split-adjusted whereas CRSP, Tiingo and WIKI closes can be literal. Its adjusted chain accounts for splits and distribution events, including source-reconstructed spinoff value. These adjustments are still provisional; we did not independently certify every historical distribution basket or security identity.

To compare with the legacy price-only study, select price return. The adjusted total-return factor is divided by `(1 + cash dividend / close)` each day to remove the source's cash-distribution field. This preserves the adjusted share/distribution chain rather than mistakenly double-applying split ratios. Benchmark and stock rankings always use the same convention. Entry values adjust the first day's return index by that day's `open / close`, so the first open-to-close move is included.

New Yahoo histories are kept in a dated cache. Their total-return chain is reconstructed using `(close + cash dividend) / previous close`, on the vendor's split-adjusted share basis, rather than splicing a differently defined adjusted-close series. The new tail is linked to the archive only at a common observed session, separately for price and total indices. A missing splice anchor is not filled.

Sourced cash acquisitions become zero-interest cash receivables at their actual cash consideration, held uninvested through year-end: Cablevision ($34.90 on June 21, 2016), Red Hat ($190 on July 9, 2019), and WBD ($31.01666668 on October 6, 2026). See `momentum_corporate_actions.json`, `cash_acquisitions.json` and their official completion filings. Unsupported acquisitions and delistings remain explicit limitations. The primary archive uses security-specific suffixed tickers where needed; a recycled ticker is never automatically mapped to a different old issuer.

## Metrics and tax illustration

Before-tax metrics include final value, profit/loss, cumulative return, CAGR, daily maximum drawdown, Sharpe, annual volatility, best/worst year, years beating SPY and QQQ, and annual filter-qualified counts. The chart starts with a pre-entry cash anchor, so initial losses enter drawdown. Daily returns include each January opening-to-closing move; synthetic cash anchors are not extra volatility observations. CAGR uses one period per complete year plus the fraction of final-year NYSE sessions elapsed. Daily sample standard deviation × √252 gives annual volatility. Sharpe is mean daily excess return / sample daily standard deviation × √252, using `(1 + annual risk-free rate)^(1/252) − 1`. Flat series have undefined Sharpe, not an invented zero. Risk metrics exclude intraday troughs.

Configurable short-term, long-term and distribution tax rates illustrate tax drag. The model taxes cash distributions as they arise, reinvests only the net amount, increases the reinvested position's cost basis, and taxes positive per-position capital gains on a modeled sale. Held cash acquisition proceeds trigger realization on their effective dates. Otherwise YTD unrealized capital gains are not taxed unless hypothetical liquidation is selected. January-to-December holdings are one year or less and therefore short-term; long-term classification requires more than a year. The short/long classifier is tested at the anniversary boundary.

**This is an estimate, not a complete tax-lot ledger or tax return.** Per-position loss credits, inter-position netting, carryforwards, wash-sale rules, distribution character, special reorganization basis, state tax, treaties and withholding are not modeled. A single distribution rate applies to the source cash-distribution field. Treating reinvested distribution basis at the position level does not track individual dividend lots. Compare scenarios under the same stated simplifications. No additional cash pays taxes: estimated payments reduce portfolio capital. See [IRS capital gains guidance](https://www.irs.gov/taxtopics/tc409) and [Publication 550](https://www.irs.gov/publications/p550).

## Corrections and independent checks

`outputs/momentum/baseline_corrections.csv` compares every original 2021–2026 annual strategy row with the corrected **price-return** scenario using the same initial capital and date range. Differences follow the expanded archive and primary dated membership/identity records; changing the return convention to total return is a separate decision. Original report and CSV bytes are preserved in `baseline-2021-2026/`; `input_hashes.json` records the original cached input hashes.

Independent Nasdaq checks cover the new selected historical execution-price ratios where the endpoint supplies observations. This build has **109 matches, 1 disagreement and 90 unavailable comparisons** at a 0.5 percentage-point ratio tolerance. Disagreements and unavailable delisted tickers remain in `outputs/momentum/independent_price_checks.csv`; they do not overwrite primary prices. These are price execution checks, not independent certification of dividends, prior-year ranking returns, all historical leaders or all membership events. The archive's own published verification report is source documentation, not our independent audit.

## Reproduce

Use Python 3.13+ and the pinned `requirements.txt`. The calculation engine and tests use Node.js 22+ without third-party dependencies. From this directory:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
# For a completely fresh checkout, retrieve the original pinned static files first.
python retrieve.py
# Additional inputs are kept separate; successful new snapshots are immutable.
python retrieve_momentum.py
python build_momentum_data.py
python verify_momentum_sources.py
node build_momentum_results.mjs
python render_momentum.py
node --test tests/test_momentum.mjs
python -m unittest discover -s tests -v
```

The additional retrieval uses the prior completed New York date, capped at December 31, 2026. `build_momentum_data.py --as-of YYYY-MM-DD` can reproduce a saved dated snapshot; retain its corresponding quote cache directory. Re-running against a new date fetches a new directory. Do not delete old caches to refresh. Raw caches are ignored by Git; `momentum_sources.json` records source URLs, retrieval times and hashes. Retrieval also uses the pinned `snapshot-2026-12` archive, membership snapshots and quality reports. The earlier `snapshot-2026-10` archive remains untouched.

`node verify_momentum.mjs` uses Playwright and installed Chrome to exercise desktop, tablet and mobile layouts, calculation controls, all 54 scenario rows, chart toggles, stock expansion, watchlist, CSV download and validation errors. Install Playwright in your own environment if it is not already available. Preview images are generated under ignored `outputs/previews/`.

The legacy `backtest.py`, `report_dashboard.py`, `build_workbook.mjs` and their tests remain. The legacy renderer writes `backtest_report.html` only; it cannot overwrite the new `index.html`. The preserved workbook is a snapshot of the previous report; new scenario results are available as CSV. `baseline-2021-2026/README.md` documents that earlier engine and workbook. The new renderer embeds the tested engine; browser calculations and Node exports use the same code.

## Outputs and deployment

`outputs/momentum/validation_summary.json` holds the default and common-window summaries, date cutoff and investigation counts. CSVs include full rankings, coverage, missing records, yearly returns, common-window trades/daily values, fallback sensitivities, baseline corrections and independent execution checks. The UI can also export the currently selected settings and metrics.

The GitHub Pages deployment serves repository-root `index.html` with `.nojekyll`. Supporting methodology, audit CSVs, source code and the original report are deployed alongside it, so their links work. No browser API keys or raw market-data caches are published. Public availability of a vendor endpoint or an archive's code license does not establish raw-data redistribution rights; review vendor terms before sharing raw inputs.

## What this research can establish

Use matched dates and the same return convention to compare filtered and unfiltered momentum, concentration, drawdown, Sharpe and tax assumptions. The fallback comparison makes otherwise hidden decisions measurable. The provisional 2027 watchlist uses 2026 YTD returns and the latest available dated membership snapshot; January 2027 membership and final 2026 performance are not yet certified. Unknown sectors are labeled rather than guessed.

Missing data, retrospective source revisions, unverified issuer events, a small number of exceptional winners and changing market regimes limit any inference about sustainability. A profitable backtest is not a forward return estimate. The remaining 2010–2017 successor-security gaps must be resolved before claiming a complete full-period comparison of all eight strategies.
