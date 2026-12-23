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
