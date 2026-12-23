# Independent S&P 500 winners backtest, 2021–2026

Open `index.html` (the GitHub Pages entry point) or `backtest_report.html` directly in a browser. It is standalone, including its interactive chart library, and works offline. `backtest_results.xlsx` contains the requested six worksheets plus sensitivity, coverage, missing records and price comparisons. All values are USD.

## 2026 extension

The default range is 2021–2026, ending at the last completed day in New York, capped at December 31, 2026. The checked-in report runs through **December 21, 2026**. The unfinished final year is labeled **2026 YTD**; its closing values are mark-to-market valuations, not a simulated December sale. Future prices are excluded. All portfolios use the same final trading session and missing selected-stock prices stop the calculation.

From the repository root, refresh and rebuild with:

```sh
backtest/.venv/bin/python backtest/backtest.py --refresh --as-of 2026-12-21
backtest/.venv/bin/python backtest/retrieve.py --secondary --as-of 2026-12-21
backtest/.venv/bin/python backtest/backtest.py --as-of 2026-12-21 --excel
```

Omit `--as-of` to use the default cutoff. Successful Yahoo refreshes replace cached histories; pinned static archives remain cached. The October archive remains the historical baseline; the December archive supplements WBD's prices through its final trading day. Both archives are pinned and hashed. WBD's cash acquisition is sourced in `cash_acquisitions.json` and `source_references.json`. The renderer writes both HTML entry points together. Publishing the hosted GitHub Pages repository is a separate step.

## Research status

**Provisional.** This project executes all four strategies on the rankable historical universe. It does not claim that the displayed selections are the true complete-universe winners. Missing former-constituent data can change the rankings, particularly Signature Bank for 2022. `validation_report.md` and `outputs/missing_records.csv` list the unresolved records. Records lacking a full calendar year are excluded under the stated primary ranking rule; the available-history sensitivity handles new listings separately.

The downloaded archive recovered Marathon Oil and Hess. It is a raw OHLC source, never an input of stock selections or backtest findings. Its delisted prices are attributed to Tiingo through a public archive rather than a direct authenticated Tiingo retrieval. Yahoo and Nasdaq execution prices are compared where obtainable. No external backtest conclusions were used.

## macOS setup

Install Python 3.13 with Homebrew if needed (`brew install python@3.13`). From this directory:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python retrieve.py
python backtest.py
python retrieve.py --secondary
python backtest.py
python -m unittest discover -s tests -v
open backtest_report.html
```

## Ubuntu setup

Use a Python 3.13 environment. On an Ubuntu release providing it:

```bash
sudo apt update
sudo apt install python3.13 python3.13-venv
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python retrieve.py
python backtest.py
python retrieve.py --secondary
python backtest.py
python -m unittest discover -s tests -v
xdg-open backtest_report.html
```

If your Ubuntu repository does not provide Python 3.13, use an existing Python 3.13 installation or environment manager. The pinned NumPy version requires a modern Python release.

## Excel generation

The delivered workbook was built, recalculated, inspected and rendered with `@oai/artifact-tool`. In Codex, link the provided artifact-tool runtime `node_modules` into this directory, then run:

```bash
python backtest.py --excel
```

`build_workbook.mjs` is the reusable workbook builder. A normal Python rerun regenerates HTML, CSV, JSON and Markdown but **does not update the Excel workbook** unless `--excel` is passed. Outside Codex, the workbook builder requires an accessible `@oai/artifact-tool` installation. The existing XLSX opens independently in Excel or LibreOffice. Its Trades sheet has live share, proceeds, profit and return formulas, and Summary has total return and CAGR formulas. Other reported metrics are historical calculation snapshots; editing an Excel cell does not rerun the Python stock-selection engine.

## Execution and definitions

- January eligibility comes from historical snapshots immediately before January 1. It is never substituted with today's constituents. The two public membership datasets share ancestry and disagree on several early-period names. S&P DJI announcements verify selected new entrants, rather than every constituent in every snapshot.
- Primary ranking: last December close / earlier December close − 1, using split-adjusted, dividend-unadjusted prices. Stocks joining the index during the ranking year receive full-year price history if available. New stocks without a prior December price are excluded from the primary rule. Available-history sensitivity starts from the first available ranking-year close, without annualizing.
- Buy at the first trading day's opening OHLC field; sell at the final trading day's closing OHLC field. Fractional shares and equal allocations at entry. No interim rebalancing. The NYSE calendar includes the January 9, 2025 market closure.
- Daily portfolio value is the sum of shares × daily closes. No missing selected-stock prices are forward filled. Zero-interest cash spans each December exit to January entry. Every year has a pre-entry cash valuation anchor; the first-day open-to-close loss is included in risk calculations.
- Yahoo OHLC is on a split-adjusted share basis; Tiingo archived literal OHLC is normalized with ordinary split factors. Dividends and Adjusted Close are excluded. Non-integer factors may encode spinoffs and are flagged, not certified as ordinary splits. The full universe's distributions are not completely audited.
- `buy_price`, `sell_price` and `shares_adjusted` use a common adjusted-share basis. `actual_*_price_reconstructed` and `actual_*_shares` reconstruct the literal trade basis using the retrieved subsequent ordinary split records. These reconstructed tape prices are not separately certified against historical exchange prints. WBD, selected for 2026, converts to the officially announced $31.01666668 cash consideration on October 6, 2026. Proceeds remain as zero-interest cash; pre-acquisition price gaps are still rejected.
- SPY's main benchmark follows the prompt's explicit annual sale and repurchase rule. Continuous price-only SPY buy-and-hold is a separate sensitivity. Their difference measures the omitted overnight year-end market gaps.
- Maximum drawdown uses daily closes plus initial/pre-entry capital; it excludes intraday extremes. Annualized volatility is sample daily-return standard deviation × √252. CAGR uses five completed years plus the fraction of 2026 NYSE sessions elapsed (six annual periods after year-end). CAGR/volatility is a descriptive ratio, not a Sharpe ratio.
- Portfolio balances are checked independently with Decimal arithmetic over mean price ratios as well as floating-point transaction cash flows.

## Reproducibility and data rights

`retrieve.py` pins constituent Git commits and the raw-price archive release `snapshot-2026-10`. Raw Yahoo JSON, Nasdaq responses, constituent CSVs and the Parquet archive are cached under `data/`. `data_sources.csv` records URLs, hashes, retrieval timestamps and failures. `source_references.json` links official membership and acquisition announcements. Original constituent-repository license files are retained locally when downloaded.

The market-data caches are ignored by Git. Public availability and an open-source script license do not establish market-data redistribution rights. Retain them for local research and use the versioned retrieval script to reproduce the study; review vendor terms before sharing raw data. Archive prices and live vendor histories can be revised, so the hashes identify the exact inputs of this run. `--refresh` refreshes Yahoo histories through the requested cutoff and fetches missing static sources. To retrieve a revised source intentionally, remove only its cached file first.

## Findings that remain unverified

The true top-five sets, complete-universe final balances and conclusions about an unbiased strategy require the missing historical issuer series and a complete corporate-action security master. This short sample is also too small to support a confident forward-looking recommendation. See the HTML report for the independently calculated conditional results, actual displayed stocks, annual performance, concentration and risk.

## Beginner dashboard

Open `backtest_report.html` in a browser (double-click the file). It is self-contained and works offline. To rebuild only the dashboard and audit presentation from existing calculated CSVs, without recalculating the backtest:

```sh
backtest/.venv/bin/python backtest/report_dashboard.py
```

From the repository root, `node backtest/verify_html.mjs` checks desktop, tablet and mobile layouts with installed Chrome, including chart interactions and all calculated stock rows. Preview screenshots are written to `backtest/outputs/previews/`.
