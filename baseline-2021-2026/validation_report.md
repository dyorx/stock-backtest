# Validation report

## Overall result

Provisional: the complete historical-universe research question remains unverified. Do not confuse exact calculation reconciliation with complete market-data accuracy.

- **PASS** — Top 1 2021: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 1 2022: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 1 2023: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 1 2024: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 1 2025: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 1 2026: transaction sums vs Decimal price-ratio method: Difference $0.0000000001
- **PASS** — Top 3 2021: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 3 2022: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 3 2023: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 3 2024: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 3 2025: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 3 2026: transaction sums vs Decimal price-ratio method: Difference $0.0000000001
- **PASS** — Top 5 2021: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 5 2022: transaction sums vs Decimal price-ratio method: Difference $-0.0000000000
- **PASS** — Top 5 2023: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 5 2024: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 5 2025: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — Top 5 2026: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — SPY 2021: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — SPY 2022: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — SPY 2023: transaction sums vs Decimal price-ratio method: Difference $0.0000000000
- **PASS** — SPY 2024: transaction sums vs Decimal price-ratio method: Difference $-0.0000000000
- **PASS** — SPY 2025: transaction sums vs Decimal price-ratio method: Difference $-0.0000000000
- **PASS** — SPY 2026: transaction sums vs Decimal price-ratio method: Difference $-0.0000000000
- **PASS** — Selected stock membership in historical January snapshots: All selected names occur in the dated primary universe. Official verification is partial.
- **UNVERIFIED** — Complete eligible ranking universe: 47 eligible year-stock records lack required ranking prices. Results remain conditional.
- **PASS** — No future ranking observations: Ranking end precedes every January purchase.
- **PASS** — Trading sessions and selected daily coverage: NYSE calendar checks exact entry, exit and every daily selected-stock valuation; no forward fill.
- **PASS** — Dividends excluded: OHLC closes, entry opens and sourced cash-acquisition consideration are used. Adjclose is loaded for audit, never used for returns. No dividend cash flows. Verified all-cash merger consideration is retained as zero-interest cash.
- **UNVERIFIED** — Corporate-action treatment across universe: Ordinary splits use adjusted-share basis. Non-integer split/spinoff records are flagged; full security distribution audit unavailable.
- **PASS** — Delisted stocks not silently omitted: Every universe member appears in ranking or the explicit missing-record table. Completeness is not claimed.
- **PASS** — Equal allocations sum to 100%: Fractional adjusted-basis shares; allocation checked for every portfolio-year.
- **PASS** — Returns reconcile with buy and sell prices: Direct price ratios reconcile to share proceeds.
- **PASS** — Ordinary split share-basis reconciliation: Reconstructed actual entry and exit shares times their prices equal adjusted-basis allocations and proceeds. Full-universe corporate actions remain unverified.
- **PASS** — SPY annual execution convention: Same January open and December close (latest completed close for YTD); year-end gap is zero-interest cash. Continuous hold is separate sensitivity.
- **PARTIAL** — Membership comparison: Public historical sources differ for 2021–2023. Sources share ancestry; selected leaders are compared, gaps retained.
- **PARTIAL** — Independent Nasdaq execution-price comparison: 119 matched prices, 1 disagreements, 3 unavailable stock-years.
- **PASS** — Underlying raw source traceability: Local source manifest includes URLs, versions, retrieval times and hashes. Second-source checks in outputs/price_cross_checks.csv.
- **PASS** — Downloaded source-file hashes: 577 local source files rehashed against the manifest.

## Coverage

year,members,rankable,unresolved,snapshot_date
2021,505,490,15,2020-12-21
2022,505,494,11,2021-12-20
2023,503,496,7,2022-12-22
2024,503,497,6,2023-12-18
2025,503,499,4,2024-12-23
2026,503,499,4,2025-12-22

## Missing eligible records

year,ticker,issue,ranking_start_required,ranking_end_required,mode
2021,AVB,Missing ranking-year final close,2019-12-31,2020-12-31,full
2021,CARR,Missing prior December close / incomplete calendar-year history,2019-12-31,2020-12-31,full
2021,COG,No historical price series,2019-12-31,2020-12-31,full
2021,DISCA,No historical price series,2019-12-31,2020-12-31,full
2021,EQR,No historical price series,2019-12-31,2020-12-31,full
2021,FBHS,No historical price series,2019-12-31,2020-12-31,full
2021,FRC,No historical price series,2019-12-31,2020-12-31,full
2021,HFC,No historical price series,2019-12-31,2020-12-31,full
2021,INFO,Missing ranking-year final close,2019-12-31,2020-12-31,full
2021,LB,Missing ranking-year final close,2019-12-31,2020-12-31,full
2021,OTIS,Missing prior December close / incomplete calendar-year history,2019-12-31,2020-12-31,full
2021,PEAK,No historical price series,2019-12-31,2020-12-31,full
2021,VIAC,No historical price series,2019-12-31,2020-12-31,full
2021,VNT,Missing prior December close / incomplete calendar-year history,2019-12-31,2020-12-31,full
2021,WRK,No historical price series,2019-12-31,2020-12-31,full
2022,AVB,Missing ranking-year final close,2020-12-31,2021-12-31,full
2022,DISCA,No historical price series,2020-12-31,2021-12-31,full
2022,EQR,No historical price series,2020-12-31,2021-12-31,full
2022,FBHS,No historical price series,2020-12-31,2021-12-31,full
2022,FRC,No historical price series,2020-12-31,2021-12-31,full
2022,INFO,Missing ranking-year final close,2020-12-31,2021-12-31,full
2022,OGN,Missing prior December close / incomplete calendar-year history,2020-12-31,2021-12-31,full
2022,PEAK,No historical price series,2020-12-31,2021-12-31,full
2022,SBNY,Missing ranking-year final close,2020-12-31,2021-12-31,full
2022,VIAC,No historical price series,2020-12-31,2021-12-31,full
2022,WRK,No historical price series,2020-12-31,2021-12-31,full
2023,AVB,Missing ranking-year final close,2021-12-31,2022-12-30,full
2023,CEG,Missing prior December close / incomplete calendar-year history,2021-12-31,2022-12-30,full
2023,EQR,No historical price series,2021-12-31,2022-12-30,full
2023,FRC,No historical price series,2021-12-31,2022-12-30,full
2023,PEAK,No historical price series,2021-12-31,2022-12-30,full
2023,SBNY,Missing ranking-year final close,2021-12-31,2022-12-30,full
2023,WRK,No historical price series,2021-12-31,2022-12-30,full
2024,AVB,Missing ranking-year final close,2022-12-30,2023-12-29,full
2024,EQR,No historical price series,2022-12-30,2023-12-29,full
2024,KVUE,Missing prior December close / incomplete calendar-year history,2022-12-30,2023-12-29,full
2024,PEAK,No historical price series,2022-12-30,2023-12-29,full
2024,VLTO,Missing prior December close / incomplete calendar-year history,2022-12-30,2023-12-29,full
2024,WRK,No historical price series,2022-12-30,2023-12-29,full
2025,AVB,Missing ranking-year final close,2023-12-29,2024-12-31,full
2025,EQR,No historical price series,2023-12-29,2024-12-31,full
2025,GEV,Missing prior December close / incomplete calendar-year history,2023-12-29,2024-12-31,full
2025,SOLV,Missing prior December close / incomplete calendar-year history,2023-12-29,2024-12-31,full
2026,AVB,Missing ranking-year final close,2024-12-31,2025-12-31,full
2026,EQR,No historical price series,2024-12-31,2025-12-31,full
2026,Q,Missing prior December close / incomplete calendar-year history,2024-12-31,2025-12-31,full
2026,SNDK,Missing prior December close / incomplete calendar-year history,2024-12-31,2025-12-31,full

## Membership differences

year,primary_only,comparison_only
2021,"DOW, FOX, FOXA, IR",
2022,"DOW, FOX, FOXA, IR",
2023,"CEG, DOW, FOX, FOXA, IR",
2024,,
2025,,
2026,"APP, ARES, CRH, CVNA, EME, FISV, FIX, HOOD, IBKR, Q, SNDK","CZR, EMN, ENPH, FI, IPG, K, KMX, LKQ, MHK, MKTX, WBA"

## Limitations

No paid official point-in-time security master was available. Ticker identity, spinoff-distribution baskets and missing delisted prices require further verification. Public membership datasets share ancestry. Nasdaq and Yahoo adjustment bases may differ; disagreements are retained. This study is too small a sample to establish reliable future performance. The available-data results can be affected by survivorship bias despite historical membership reconstruction.

## Acquisition attempts and verification scope

Yahoo was requested for every January-universe ticker, with three attempts for failures. Nasdaq could not supply MRO and HES after acquisition. Stooq download attempts returned HTTP 404 or a JavaScript challenge, so no Stooq data were used. The versioned raw archive recovered MRO and HES from Tiingo-attributed OHLC; these execution prices lack a second daily-provider confirmation. SBNY only has recent OTC history in the retrieved public sources, not the required 2020–2022 history. No substitute annual percentage or guessed transaction was inserted. WBD converts to a cash receivable on 2026-10-06 at the officially announced $31.01666668 per share; this cash remains uninvested through the final valuation date.

Synthetic engine tests cover: share/cash-flow reconciliation, initial drawdown, missing-price rejection, no future-price ranking and the January 9, 2025 special market closure. This establishes engine behavior, not completeness of historical vendor data.

## Dashboard methodology and references

# Detailed methodology

Each January universe is the latest historical membership snapshot before January 1, normalized only for share-class punctuation and continuous issuer ticker renames. Ranking uses the preceding year's last close divided by the earlier December's last close, minus one. Midyear index entrants receive their entire calendar-year stock history if available. The primary rule requires both year-end prices. Available-history sensitivity ranks new listings from their first observed close to year-end, without annualizing.

Each annual portfolio buys fractional shares at the first NYSE trading day's open and sells at the final NYSE trading day's close for completed years. The unfinished 2026 period ends at the last requested completed NYSE session and is marked YTD; holdings are valued at that close. Allocations are equal at entry and drift during the year. Shares times daily closes determine daily values. Cash earns zero between December exit and January entry. No dividends, fees, taxes, slippage, interest or additional deposits are included.

Yahoo's OHLC fields are split-adjusted; Adjusted Close is never used. The calculation uses trade prices and share quantities on a common adjusted-share basis. The dashboard displays the existing reconstructed historical per-share price fields, as explained in the final review. Actual prices and shares can be reconstructed using subsequent ordinary split ratios. Non-integer ratios that may represent spinoffs are flagged. A full-universe corporate-action audit is incomplete: acquired issuers are not replaced with acquirer history; WBD converts to a zero-interest cash receivable of $31.01666668 per share effective October 6, 2026, using the official completion announcement and spinoff baskets are not invented.

The prompt describes SPY as both buy-and-hold and annual exit/reentry. The main benchmark follows the explicit annual execution rule; a continuous SPY price-only buy-and-hold sensitivity is also calculated. Annual volatility is the sample standard deviation of daily close-to-close portfolio returns times √252, including the first entry day's open-to-close return. Daily drawdown includes the initial $10,000 and pre-entry cash anchors. Intraday troughs are not measured. CAGR uses five complete years plus the fraction of 2026 NYSE trading sessions elapsed, becoming six periods at year-end.

Membership comes from versioned public historical datasets, with selected new entrants checked against S&P DJI announcements. The comparison datasets share some ancestry and are not independent licensed official feeds. Nasdaq historical OHLC provides an independent price comparison where available. Cached public data may be revised by its vendors, and archive provenance is shown separately.

## Rule sensitivities

```csv
strategy,start_value,final_value,total_return,CAGR,years_beating_SPY,max_drawdown,annualized_volatility,best_year,best_return,worst_year,worst_return,return_volatility_ratio,scenario,notes
Top 1,10000.0,375277.1503374082,36.52771503374082,0.8349208406655695,5.0,-0.7478029957675321,0.6725835452101285,2026.0,2.007161732918805,2023.0,-0.041573036666221475,1.241363763076784,Available-history ranking,Conditional on available-data universe
Top 3,10000.0,166709.639714778,15.6709639714778,0.6018106127467229,5.0,-0.6588758866394602,0.5226578726048942,2026.0,1.595277974734881,2023.0,0.11567772280508248,1.1514427396785136,Available-history ranking,Conditional on available-data universe
Top 5,10000.0,86239.45948443549,7.623945948443549,0.434429674942586,5.0,-0.6316187797327909,0.4712911599440198,2026.0,1.1210100133002205,2022.0,-0.0018389732178621943,0.9217861735284569,Available-history ranking,Conditional on available-data universe
SPY,10000.0,19249.792392544387,0.9249792392544387,0.11590110982785684,0.0,-0.25534710777431724,0.16982415953702068,2021.0,0.2655138273552837,2022.0,-0.19708166601505261,0.6824771583962473,Available-history ranking,Conditional on available-data universe
Top 1,10000.0,245986.74741000505,23.598674741000504,0.7096261822312413,5.0,-0.6500944853655648,0.5974983936282399,2024.0,1.7879504095683583,2023.0,-0.021949224722912608,1.1876620754109788,First-day-close entry,Conditional on available-data universe
Top 3,10000.0,173912.85661287335,16.391285661287334,0.6131965854765931,5.0,-0.5787070513491798,0.4931644651369733,2026.0,1.2053016239137677,2023.0,0.12908452633435696,1.2433916651036112,First-day-close entry,Conditional on available-data universe
Top 5,10000.0,59652.80482722526,4.965280482722527,0.348576173516125,5.0,-0.5158682984986422,0.4174131323462802,2026.0,0.6710492818409584,2022.0,-0.0026732146612111762,0.835086743813683,First-day-close entry,Conditional on available-data universe
SPY,10000.0,19927.760763197064,0.9927760763197064,0.12238749057302867,0.0,-0.2575450172252802,0.16957119283881358,2021.0,0.28788736259166803,2022.0,-0.19945155111593815,0.7217469460709902,First-day-close entry,Conditional on available-data universe
SPY,,19490.021188538965,0.9490021188538966,0.11822091721962025,,,,,,,,,Continuous buy-and-hold,"No December liquidation; includes all overnight gaps, excludes dividends"
```

## Source references

- [S&P DJI: Tesla addition](https://press.spglobal.com/2020-11-30-S-P-Dow-Jones-Indices-Announces-Implementation-of-Teslas-Addition-to-S-P-500): TSLA effective December 21, 2020
- [S&P DJI: Etsy addition](https://press.spglobal.com/2020-09-04-Etsy-Teradyne-and-Catalent-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600): ETSY effective September 21, 2020
- [S&P DJI: Moderna addition](https://press.spglobal.com/2021-07-15-Moderna-Set-to-Join-S-P-500): MRNA effective July 21, 2021
- [S&P DJI: Signature Bank addition](https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20211203-1445690/1445690_5shuffle64pr.pdf): SBNY effective December 20, 2021; historical prices still missing
- [S&P DJI: Uber and Builders FirstSource additions](https://press.spglobal.com/2023-12-01-Uber-Technologies%2C-Jabil-and-Builders-FirstSource-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600): UBER and BLDR effective December 18, 2023
- [S&P DJI: Palantir addition](https://press.spglobal.com/2024-09-06-Palantir-Technologies%2C-Dell-Technologies%2C-and-Erie-Indemnity-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600): PLTR effective September 23, 2024
- [S&P DJI: Vistra addition](https://press.spglobal.com/2024-05-03-Vistra-Set-to-Join-S-P-500-Aaon-to-Join-S-P-MidCap-400-Marathon-Digital-Holdings-to-Join-S-P-SmallCap-600): VST effective May 8, 2024
- [ConocoPhillips: Marathon Oil acquisition](https://www.conocophillips.com/news-media/story/conocophillips-completes-acquisition-of-marathon-oil-corporation/): MRO acquired November 22, 2024; backtest holds it only in 2022
- [Chevron: Hess acquisition](https://www.chevron.com/newsroom/2025/q3/chevron-completes-acquisition-of-hess-corporation): HES acquired July 18, 2025; backtest holds it only in 2023
- [Yahoo historical-price adjustment definitions](https://in.help.yahoo.com/kb/finance/adjusted-close-sln28256.html): Adjusted Close includes dividends and is excluded from this analysis
- [WBD cash acquisition completion, October 6, 2026](https://www.sec.gov/Archives/edgar/data/2041610/000110465926113913/tm2626659d7_ex99-1.htm): Cash merger consideration per share. Treat as a zero-interest cash receivable from the effective date; no reinvestment. Official consideration: $31.01666668 per share.

The file `data_sources.csv` records retrieval provenance and file hashes. Detailed trades, prices, contributions and validation logs remain in `outputs/` and `backtest_results.xlsx`. The dashboard uses these same calculated results; money is displayed to cents and returns to one decimal place. Stock profit examples use the five-stock portfolio only.

## Historical review of the original 2021–2025 run

The following review predates the 2026 extension; its counts and figures describe that original run.

## Final ranking, membership and corporate-action review

Review date: October 12, 2026. This review changes the presentation and expands the audit. It does not change the cached ranking, trade, daily-value, summary, sensitivity or workbook results. All pre-existing `outputs/*.csv` files match the SHA-256 hashes saved before this review in `data/final_review/baseline_hashes.json`.

### Decision and material findings

**The complete historical-universe top-five selections remain unverified. We found a concrete challenge to the 2021 fifth-place selection, rather than establishing that the gaps have no impact.** The current report continues to describe the existing available-data calculation; it is not a corrected complete-universe backtest.

Nine of the 43 records concern newly traded companies without the required previous-December closing price. Issuer or SEC announcements confirm their launches after that required date. Under the existing full-calendar-year rule, these nine cannot enter the primary ranking. This is a rule-based exclusion, not an assumption that their returns were poor. An alternative partial-history rule could select them; the existing available-history sensitivity uses a different rule and does not resolve the other missing records.

The remaining **34 entries cannot be dismissed**: one has independently supported evidence that challenges the displayed fifth-place cutoff, and 33 still lack sufficient verified endpoint and identity data. We cannot put an upper bound on the ranking returns of those 33. No year has been certified to have complete top-five coverage.

### L Brands: concrete evidence of potential selection impact

The [issuer's SEC filing](https://www.sec.gov/Archives/edgar/data/701985/000114036121026658/nt10026698x7_8k.htm) confirms that L Brands (LB) became Bath & Body Works (BBWI), with the ticker change on August 3, 2021. It also confirms that holders received one Victoria's Secret (VSCO) share for each three parent shares after the August 2, 2021 separation. The modern LB ticker now refers to LandBridge, not L Brands. A naive query of LB cannot resolve this historical security.

Existing Yahoo BBWI history has normalized closes of 14.64834309 on December 31, 2019 and 30.06467247 on December 31, 2020, implying **105.2428%**. A new [Nasdaq BBWI historical query](https://api.nasdaq.com/api/quote/BBWI/historical?assetclass=stocks&fromdate=2019-12-01&todate=2025-12-31&limit=5000), retained in `data/final_review/nasdaq-BBWI.json`, gives normalized closes of 14.6248 and 30.0163, implying **105.2425%**. The two providers use slightly different price levels; the inferred annual ratios agree within 0.00036 percentage points. These normalized values are not presented as the original tape prices.

That return is above the displayed 2021 fifth-place return for ALB, **101.9715%**. If the historical endpoints are accepted on a consistent pre-separation share basis, LB outranks ALB within the available comparison set. Other missing stocks could outrank both. This is strong evidence that the shown 2021 Top 5 list should not be treated as the verified historical top five.

A verified replacement portfolio has **not** been calculated. It requires the actual January 2021 LB opening price on the original share basis, daily parent values before the separation, the BBWI and VSCO shares thereafter, and December prices for both holdings, with independently reconciled adjustment factors. Using only post-separation BBWI price growth as the 2021 LB holding return would discard VSCO shares; treating the vendor's non-integer separation factor as an ordinary stock split would also be incorrect. The existing selected-stock transaction file contains no verified LB/VSCO holding. We therefore retain the original conditional results and explicitly flag the challenged selection, rather than inventing a replacement return. This is an unresolved historical-coverage correction, not an arithmetic correction to the displayed holdings.

### Fifth-place thresholds and all 43 records

A missing company's properly verified prior-year price return above the cutoff below would challenge the displayed fifth-place stock; an exact tie would need the existing ticker-order tie-break. A below-cutoff statement requires actual evidence, not industry assumptions or subsequent bankruptcy. The dates shown are ranking endpoints, not purchase/sale dates.

| Purchase year | Displayed fifth stock | Prior-year cutoff | Missing entries | New-history exclusions | Other entries needing resolution |
|---|---|---:|---:|---:|---:|
| 2021 | ALB | 101.9715% | 15 | 3 | 12 |
| 2022 | F | 136.2912% | 11 | 1 | 10 |
| 2023 | SLB | 78.4975% | 7 | 1 | 6 |
| 2024 | UBER | 148.9689% | 6 | 2 | 4 |
| 2025 | AXON | 130.0623% | 4 | 2 | 2 |

| Year | Historical ticker | Required ranking closes | Fifth-place cutoff | Can this record change the displayed top five? | Evidence / next check |
|---|---|---|---:|---|---|
| 2021 | AVB | 2019-12-31 → 2020-12-31 | 101.9715% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2021 | CARR | 2019-12-31 → 2020-12-31 | 101.9715% | No, under the unchanged full-year rule | [Regular trading launched 2020-04-03](https://www.carrier.com/truck-trailer/en/uk/news/news-article/carrier_becomes_independent__publicly_traded_company_begins_trading_on_new_york_stock_exchange.html); no required earlier-December price. |
| 2021 | COG | 2019-12-31 → 2020-12-31 | 101.9715% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2021 | DISCA | 2019-12-31 → 2020-12-31 | 101.9715% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2021 | EQR | 2019-12-31 → 2020-12-31 | 101.9715% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2021 | FBHS | 2019-12-31 → 2020-12-31 | 101.9715% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2021 | FRC | 2019-12-31 → 2020-12-31 | 101.9715% | Potentially; not ruled out | Bank failure does not establish earlier annual returns; historical common-stock prices required. |
| 2021 | HFC | 2019-12-31 → 2020-12-31 | 101.9715% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2021 | INFO | 2019-12-31 → 2020-12-31 | 101.9715% | Potentially; not ruled out | Modern INFO prices are for Harbor PanAgora ETF; do not substitute for IHS Markit. |
| 2021 | LB | 2019-12-31 → 2020-12-31 | 101.9715% | Evidence challenges 2021 fifth place | LB → BBWI issuer identity confirmed; two provider ratios ~105.24% exceed cutoff. LB/VSCO holding still unverified. |
| 2021 | OTIS | 2019-12-31 → 2020-12-31 | 101.9715% | No, under the unchanged full-year rule | [Regular trading launched 2020-04-03](https://www.sec.gov/Archives/edgar/data/1781335/000114036120007885/nc10010458x4_ex99-1.htm); no required earlier-December price. |
| 2021 | PEAK | 2019-12-31 → 2020-12-31 | 101.9715% | Potentially; not ruled out | Healthpeak reused DOC after 2024 merger; old DOC was Physicians Realty. CIK/share-basis mapping needed. |
| 2021 | VIAC | 2019-12-31 → 2020-12-31 | 101.9715% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2021 | VNT | 2019-12-31 → 2020-12-31 | 101.9715% | No, under the unchanged full-year rule | [Regular trading launched 2020-10-09](https://investors.vontier.com/press-releases/press-releases-details/2020/Vontier-Completes-Separation-from-Fortive-and-Launches-as-an-Independent-Publicly-Traded-Company/default.aspx); no required earlier-December price. |
| 2021 | WRK | 2019-12-31 → 2020-12-31 | 101.9715% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2022 | AVB | 2020-12-31 → 2021-12-31 | 136.2912% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2022 | DISCA | 2020-12-31 → 2021-12-31 | 136.2912% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2022 | EQR | 2020-12-31 → 2021-12-31 | 136.2912% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2022 | FBHS | 2020-12-31 → 2021-12-31 | 136.2912% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2022 | FRC | 2020-12-31 → 2021-12-31 | 136.2912% | Potentially; not ruled out | Bank failure does not establish earlier annual returns; historical common-stock prices required. |
| 2022 | INFO | 2020-12-31 → 2021-12-31 | 136.2912% | Potentially; not ruled out | Modern INFO prices are for Harbor PanAgora ETF; do not substitute for IHS Markit. |
| 2022 | OGN | 2020-12-31 → 2021-12-31 | 136.2912% | No, under the unchanged full-year rule | [Regular trading launched 2021-06-03](https://www.organon.com/wp-content/uploads/sites/2/2024/04/2023-FY-Proxy-Statement.pdf); no required earlier-December price. |
| 2022 | PEAK | 2020-12-31 → 2021-12-31 | 136.2912% | Potentially; not ruled out | Healthpeak reused DOC after 2024 merger; old DOC was Physicians Realty. CIK/share-basis mapping needed. |
| 2022 | SBNY | 2020-12-31 → 2021-12-31 | 136.2912% | Potentially; not ruled out | Only recent OTC history retrieved; original bank endpoints absent. 2022 ranking requires 2020–2021 closes. |
| 2022 | VIAC | 2020-12-31 → 2021-12-31 | 136.2912% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2022 | WRK | 2020-12-31 → 2021-12-31 | 136.2912% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2023 | AVB | 2021-12-31 → 2022-12-30 | 78.4975% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2023 | CEG | 2021-12-31 → 2022-12-30 | 78.4975% | No, under the unchanged full-year rule | [Regular trading launched 2022-02-02](https://www.constellationenergy.com/news/2022/constellation-launches-as-largest-u-s--clean-energy-company-afte.html); no required earlier-December price. |
| 2023 | EQR | 2021-12-31 → 2022-12-30 | 78.4975% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2023 | FRC | 2021-12-31 → 2022-12-30 | 78.4975% | Potentially; not ruled out | Bank failure does not establish earlier annual returns; historical common-stock prices required. |
| 2023 | PEAK | 2021-12-31 → 2022-12-30 | 78.4975% | Potentially; not ruled out | Healthpeak reused DOC after 2024 merger; old DOC was Physicians Realty. CIK/share-basis mapping needed. |
| 2023 | SBNY | 2021-12-31 → 2022-12-30 | 78.4975% | Potentially; not ruled out | Only recent OTC history retrieved; original bank endpoints absent. 2022 ranking requires 2020–2021 closes. |
| 2023 | WRK | 2021-12-31 → 2022-12-30 | 78.4975% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2024 | AVB | 2022-12-30 → 2023-12-29 | 148.9689% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2024 | EQR | 2022-12-30 → 2023-12-29 | 148.9689% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2024 | KVUE | 2022-12-30 → 2023-12-29 | 148.9689% | No, under the unchanged full-year rule | [Regular trading launched 2023-05-04](https://www.kenvue.com/media/kenvue-trading-on-nyse); no required earlier-December price. |
| 2024 | PEAK | 2022-12-30 → 2023-12-29 | 148.9689% | Potentially; not ruled out | Healthpeak reused DOC after 2024 merger; old DOC was Physicians Realty. CIK/share-basis mapping needed. |
| 2024 | VLTO | 2022-12-30 → 2023-12-29 | 148.9689% | No, under the unchanged full-year rule | [Regular trading launched 2023-10-02](https://investors.veralto.com/2023-10-02-Veralto-Begins-Trading-as-Public-Company); no required earlier-December price. |
| 2024 | WRK | 2022-12-30 → 2023-12-29 | 148.9689% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2025 | AVB | 2023-12-29 → 2024-12-31 | 130.0623% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2025 | EQR | 2023-12-29 → 2024-12-31 | 130.0623% | Potentially; not ruled out | Verified historical endpoints still unavailable; identity and adjustment basis required. |
| 2025 | GEV | 2023-12-29 → 2024-12-31 | 130.0623% | No, under the unchanged full-year rule | [Regular trading launched 2024-04-02](https://www.gevernova.com/news/press-releases/ge-vernova-completes-spin-off-begins-trading-new-york-stock-exchange); no required earlier-December price. |
| 2025 | SOLV | 2023-12-29 → 2024-12-31 | 130.0623% | No, under the unchanged full-year rule | [Regular trading launched 2024-04-01](https://investors.solventum.com/financials/sec-filings/content/0001964738-24-000013/solv-20240331.htm); no required earlier-December price. |

### Fresh retrieval attempts and ticker identities

The review retried Yahoo historical charts and independent Nasdaq historical queries for AVB, EQR, COG, DISCA, FBHS, FRC, HFC, INFO, LB, PEAK, VIAC, WRK and SBNY. Full URLs, HTTP status and observation counts are retained in `data/final_review/retrieval_review.json` and `nasdaq_retrieval_review.json`, with raw responses alongside them. No new response was inserted into the backtest price cache.

- Yahoo returned HTTP 400 for AVB and EQR and HTTP 404 for eight retired tickers. INFO, LB and SBNY returned only 2024+ observations in the requested range, not their required ranking endpoints. INFO identified Harbor PanAgora Dynamic Large Cap Core ETF; LB identified LandBridge. Nasdaq supplied no rows for twelve original symbols and supplied only the modern LandBridge history for LB. HTTP 200 alone is not evidence of usable historical prices.
- BBWI is a specifically supported historical-identity bridge for LB. It is not interchangeable with a complete LB/VSCO portfolio across the separation.
- [Cabot/Cimarex's completion announcement](https://www.sec.gov/Archives/edgar/data/858470/000110465921122041/tm2129019d1_ex99-1.htm) supports COG → CTRA after the October 1, 2021 combination. [HF Sinclair's issuer filings](https://www.hfsinclair.com/investor-relations/Name-Change--Redomestication-Filings/default.aspx) identify the March 14, 2022 new holding company associated with HFC → DINO. These are retrieval leads; neither supplies the required verified daily endpoints in this review.
- [Fortune Brands' separation announcement](https://www.fbin.com/stories/fortune-brands-completes-separation-of-masterbrand/) identifies FBHS → FBIN and the MasterBrand separation in December 2022. [Discovery's SEC filing](https://www.sec.gov/Archives/edgar/data/1437107/000119312522103051/d328161d8k.htm) describes the April 2022 conversion of Discovery share classes into WBD. These records establish why a bare ticker mapping needs corporate-action and share-class checks; successor price histories were not blindly substituted.
- [Healthpeak's merger announcement](https://ir.healthpeak.com/news/news-details/2024/Healthpeak-Properties-Closes-Merger-with-Physicians-Realty-Trust/default.aspx) confirms that PEAK subsequently used DOC. The pre-merger DOC ticker referred to a different issuer. A current DOC download alone does not validate historical PEAK prices.

The source responses are evidence of this retrieval's limitations, not proof that the prices cannot be obtained from a licensed delisted-security database. Exact raw prices, not externally published annual rankings or performance tables, are required before changing a portfolio.

### Historical membership review

The dated primary snapshots are December 21, 2020; December 20, 2021; December 22, 2022; December 18, 2023; and December 23, 2024. The primary and comparison repositories are pinned in `data/membership_revision.json` and `second_membership_revision.json`; their shared ancestry still prevents treating agreement as independent official verification.

All 25 displayed stock-year selections were rechecked against the primary pre-January snapshots. All also occur in the comparison snapshots. This establishes consistency of the current selections, not complete historical universe membership.

The 13 differing membership entries are DOW, FOX, FOXA and IR in each of 2021–2023, plus CEG in 2023. Official evidence supports the primary source's inclusion side:

- [S&P DJI's March 26, 2019 Dow announcement](https://press.spglobal.com/2019-03-26-Dow-Set-to-Join-S-P-500-and-S-P-100-Brighthouse-Financial-and-Trex-Company-to-Join-S-P-MidCap-400-Pitney-Bowes-and-Xenia-Hotels-Resorts-to-Join-S-P-SmallCap-600) adds DOW effective April 2, 2019.
- [S&P DJI's March 14, 2019 Fox announcement](https://press.spglobal.com/2019-03-14-Fox-Set-to-Join-S-P-500-Adobe-to-Join-S-P-100) says both surviving Fox share classes remain in the S&P 500 and become FOXA and FOX. This is evidence against treating the comparison source's absent entries as exclusions.
- [S&P DJI's Gardner Denver announcement](https://www.prnewswire.com/news-releases/gardner-denver-holdings-set-to-join-sp-500-cimarex-energy-to-join-sp-midcap-400-301013089.html) adds the issuer becoming the new Ingersoll Rand effective March 3, 2020. The old IR issuer became Trane (TT). Historical ticker reuse makes pre-2020 IR price identity a separate issue; the index announcement is not validation of an arbitrary current IR series.
- [S&P DJI's January 26, 2022 announcement](https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20220126-1449438/1449438_546-excstlgwb.pdf) adds CEG effective February 2, 2022, before the January 2023 universe. CEG still lacks the December 2021 standalone price required by the full-year ranking rule.

These addition notices and both snapshot checks support the targeted disagreements. They do not constitute a complete reconstruction of every intervening addition/deletion or a licensed January security master. Existing entrant announcements in the references establish TSLA, ETSY, MRNA, UBER, BLDR, PLTR and VST inclusion before their selected January dates. Signature Bank's December 20, 2021 addition is confirmed by the cited S&P DJI release, so its missing 2021 ranking prices are a real coverage issue, not permission to drop it.

For the 12 differing entries with full-year ranking prices, their ranks and returns under the existing data are listed below; none enters the displayed top five. CEG is the separately documented full-year-history exclusion. This bounds the effect of these particular snapshot differences on the current calculations only, not the remaining missing-price issuers.

| Year | Ticker | Existing rank | Existing prior-year return |
|---|---|---:|---:|
| 2021 | DOW | 292 | 1.4069% |
| 2021 | FOX | 427 | -20.6593% |
| 2021 | FOXA | 435 | -21.4459% |
| 2021 | IR | 130 | 24.2094% |
| 2022 | DOW | 411 | 2.1982% |
| 2022 | FOX | 295 | 18.6634% |
| 2022 | FOXA | 237 | 26.7170% |
| 2022 | IR | 173 | 35.7989% |
| 2023 | DOW | 234 | -11.1601% |
| 2023 | FOX | 274 | -16.9828% |
| 2023 | FOXA | 284 | -17.6965% |
| 2023 | IR | 262 | -15.5487% |

### Corporate actions and historical transaction-price display

The dashboard now reads the existing `actual_buy_price_reconstructed` and `actual_sell_price_reconstructed` fields from `outputs/trades.csv`. These reconstruct per-share prices at the transaction dates from the normalized calculation basis. All entries still use the existing allocations, proceeds and returns. The prices are rounded only for presentation. A split changes the number of shares, so dividing the two original per-share prices without accounting for shares can produce a misleading return.

The ordinary split ratios relevant to the shown holdings were checked against issuer evidence:

- [NVIDIA's 2021 announcement](https://nvidianews.nvidia.com/news/nvidia-announces-four-for-one-stock-split-pending-stockholder-approval-at-annual-meeting-set-for-june-3): four-for-one, with split-adjusted trading July 20, 2021. [NVIDIA's 2024 investor FAQ](https://s201.q4cdn.com/141608511/files/doc_downloads/2024/05/NVIDIA-2024-Stock-Split-FAQ.pdf): ten-for-one, split-adjusted trading June 10, 2024. The later split also explains the normalized basis of older NVDA prices.
- [Fortinet's issuer announcement](https://www.fortinet.com/corporate/about-us/newsroom/press-releases/2022/fortinet-announces-five-for-one-stock-split): five-for-one, distributed after June 22, 2022, with adjusted trading June 23. The cached event uses June 23, consistent with the trading-price basis.
- [Tesla's issuer announcement](https://ir.tesla.com/press-release/tesla-announces-three-one-stock-split): three-for-one in August 2022, after its selected 2021 holding. Reconstructing 2021 tape prices removes that later split factor.

For all 45 existing stock-plan trades plus five SPY trades, reconstructed entry shares × reconstructed entry prices reconcile to allocations and reconstructed exit shares × reconstructed exit prices reconcile to proceeds, within one-millionth of a dollar. These are arithmetic/share-basis checks. Existing Nasdaq cross-checks support normalized endpoints, not separately supplied original tape prices. MRO and HES remain the two selected stock-years without a second-provider daily-price confirmation.

[ConocoPhillips' completion release](https://www.conocophillips.com/news-media/story/conocophillips-completes-acquisition-of-marathon-oil-corporation/) places MRO's acquisition on November 22, 2024, after the 2022 holding. [Chevron's completion release](https://www.chevron.com/newsroom/2025/q3/chevron-completes-acquisition-of-hess-corporation) places HES's acquisition on July 18, 2025, after the 2023 holding. No acquirer-history substitution is needed within either displayed holding period.

The universe-wide corporate-action audit is **not complete**. Non-integer events are flagged, but the current implementation still permits flagged stocks into the ranking; it does not reconstruct spin-off baskets. Such events are not automatically errors: ordinary 3:2 splits are also non-integer. No displayed selected stock has a ranking-window non-integer flag, but that does not prove every competing stock has been ranked correctly.

The closest flagged competitor is **BBWI, rank 6 for 2022**, with an existing normalized 2021 return of 132.1329%, versus Ford's 136.2912% fifth-place cutoff. Its August 2021 VSCO separation crosses the ranking window. A verified return on the original parent plus distributed shares could differ and may cross the cutoff. This remains a separate corporate-action ranking risk even if the 2021 LB identity gap is resolved. The 2021 LB portfolio itself would also require both securities. No spin-off was silently converted into an ordinary split or a guessed cash payment during this review.

### What remains necessary before replacing results

Resolve the 33 remaining historical-price gaps with exact dates, original issuer/share-class identifiers and independently checked prices; complete LB/BBWI/VSCO daily and terminal share-basket reconstruction; review flagged competing issuers across ranking windows; and obtain a complete point-in-time membership change trail. Then regenerate rankings and every affected annual allocation, subsequent compounded balance, daily path, risk metric, sensitivity and workbook. Keep the current scenario as an archived baseline and disclose all changed selections and values. Until those data are verified, the existing provisional numbers remain conditional.
