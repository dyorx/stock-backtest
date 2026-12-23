import sys
import unittest
from pathlib import Path
from unittest.mock import patch
import numpy as np
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import backtest as b

class EngineTests(unittest.TestCase):
    def fixture(self):
        ds=b.sessions(2021)
        prices={}
        for i,t in enumerate(['A','B','C','D','E','SPY']):
            f=pd.DataFrame({'open':100.0,'close':np.linspace(80,120+i,len(ds))},index=ds)
            prices[t]=f
        ranks=pd.DataFrame([{'year':2021,'ticker':t,'rank':i+1,'company':t,'corporate_action_flag':'','previous_return':1,'ranking_start':'2019-12-31','ranking_end':'2020-12-31'} for i,t in enumerate('ABCDE')])
        return prices,ranks,ds

    @patch.object(b,'YEARS',range(2021,2022))
    def test_transactions_and_equal_weight(self):
        p,r,ds=self.fixture()
        a,t,d,s,c=b.simulate(p,r)
        self.assertAlmostEqual(a[a.strategy=='Top 3'].iloc[0].end_value,12100)
        self.assertTrue(np.allclose(t.groupby(['year','strategy']).weight.sum(),1))
        self.assertTrue(all(v['status']=='PASS' for v in c))

    @patch.object(b,'YEARS',range(2021,2022))
    def test_initial_drawdown_includes_entry_loss(self):
        p,r,ds=self.fixture()
        a,t,d,s,c=b.simulate(p,r)
        v=d['Top 1'].dropna()
        self.assertEqual(v.iloc[0],10000)
        self.assertEqual(v.iloc[1],8000)
        self.assertAlmostEqual((v/v.cummax()-1).min(),-.2)

    @patch.object(b,'YEARS',range(2021,2022))
    def test_missing_selected_price_fails(self):
        p,r,ds=self.fixture()
        p['A'].loc[ds[10],'close']=np.nan
        with self.assertRaisesRegex(ValueError,'data missing'):
            b.simulate(p,r)

    @patch.object(b,'YEARS',range(2021,2022))
    def test_rank_does_not_read_future_prices(self):
        ix=pd.to_datetime(['2019-12-31','2020-12-31','2021-01-04'])
        p={'AAA':pd.DataFrame({'close':[10,20,1e9]},index=ix),'BBB':pd.DataFrame({'close':[10,30,1]},index=ix)}
        m={t:{'name':t,'source':'synthetic'} for t in p}
        h=pd.DataFrame({'date':['2020-12-31'],'tickers':['AAA,BBB,MISSING']})
        r,g,c=b.rank_universe(p,m,h)
        self.assertEqual(r.iloc[0].ticker,'BBB')
        self.assertEqual(g.iloc[0].ticker,'MISSING')
        self.assertEqual(c.iloc[0].unresolved,1)

    def test_2025_special_market_closure(self):
        self.assertNotIn(pd.Timestamp('2025-01-09'),b.sessions(2025))
        self.assertEqual(str(b.sessions(2021)[0].date()),'2021-01-04')

    @patch.object(b, 'YEARS', range(2026, 2027))
    @patch.object(b, 'AS_OF', pd.Timestamp('2026-06-30'))
    def test_2026_ytd_valuation_and_annualization(self):
        dates = b.sessions(2026)
        prices = {t: pd.DataFrame({'open':100.0, 'close':110.0}, index=dates)
                  for t in ['A', 'B', 'C', 'D', 'E', 'SPY']}
        # Future prices must not affect YTD results.
        for f in prices.values():
            f.loc[f.index > b.AS_OF, 'close'] = 99999
        _, ranks, _ = self.fixture()
        ranks['year'] = 2026
        annual, trades, daily, selected, _ = b.simulate(prices, ranks)
        self.assertTrue((annual.end_value == 11000).all())
        self.assertEqual(daily.index.max(), pd.Timestamp('2026-06-30'))
        self.assertEqual(set(trades.sell_date), {'2026-06-30'})
        elapsed = len(b.holding_sessions(2026)) / len(dates)
        self.assertAlmostEqual(b.metrics(annual, daily).iloc[0].CAGR, 1.1**(1/elapsed)-1)
        prices['A'].loc['2026-06-30', 'close'] = np.nan
        with self.assertRaisesRegex(ValueError, 'data missing'):
            b.simulate(prices, ranks)

    @patch.object(b, 'AS_OF', pd.Timestamp('2026-10-07'))
    def test_cash_acquisition_retains_proceeds_without_filling_prior_gaps(self):
        prices = {'WBD': pd.DataFrame({'open':[29.0], 'close':[30.95]},
                                     index=pd.to_datetime(['2026-10-05']))}
        actions = []
        b.apply_cash_acquisitions(prices, actions)
        self.assertAlmostEqual(prices['WBD'].loc['2026-10-06', 'close'], 31.01666668)
        self.assertAlmostEqual(prices['WBD'].loc['2026-10-07', 'close'], 31.01666668)
        self.assertEqual(prices['WBD'].loc['2026-10-05', 'close'], 30.95)
        self.assertNotIn(pd.Timestamp('2026-10-02'), prices['WBD'].index)
        self.assertEqual(actions[0]['type'], 'cash_acquisition')

    @patch.object(b, 'AS_OF', pd.Timestamp('2026-12-31'))
    def test_full_study_annualizes_over_six_years(self):
        self.assertEqual(list(b.YEARS), list(range(2021, 2027)))
        self.assertEqual(b.annualization_years(), 6)

if __name__=='__main__':
    unittest.main()
