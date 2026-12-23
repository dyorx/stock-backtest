import sys, unittest
from pathlib import Path
import numpy as np
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import build_momentum_data as m

class ResearchInputTests(unittest.TestCase):
    def test_total_returns_separate_cash_distributions_consistently(self):
        # $100 -> $100 plus a $10 dividend: +10% total, 0% price-only.
        f=pd.DataFrame({'close':[100.,100.],'open':[100.,100.],'adj_close':[100.,110.], 'dividends':[0.,10.]},index=pd.to_datetime(['2020-12-30','2020-12-31']))
        v=m.indices(f)
        self.assertAlmostEqual(v.total.iloc[-1],1.1)
        self.assertAlmostEqual(v.price.iloc[-1],1.)
    def test_literal_split_does_not_create_a_loss_in_adjusted_chain(self):
        f=pd.DataFrame({'close':[100.,50.],'open':[100.,50.],'adj_close':[50.,50.], 'dividends':[0.,0.]},index=pd.to_datetime(['2020-12-30','2020-12-31']))
        v=m.indices(f)
        self.assertAlmostEqual(v.price.iloc[-1],1.)
        self.assertAlmostEqual(v.total.iloc[-1],1.)
    def test_invalid_adjusted_prices_are_rejected(self):
        f=pd.DataFrame({'close':[100.,50.],'open':[100.,50.],'adj_close':[100.,np.nan], 'dividends':[0.,0.]})
        self.assertIsNone(m.indices(f))
    def test_old_engine_still_has_original_investment_range(self):
        import backtest
        self.assertEqual(list(backtest.YEARS),list(range(2021,2027)))


class PublishedSnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import json
        cls.data=json.loads((Path(__file__).resolve().parents[1]/'outputs/momentum/dashboard_data.json').read_text())
    def test_rankings_never_use_holding_year_prices_or_future_membership(self):
        for year,entry in self.data['years'].items():
            january=pd.Timestamp(f'{year}-01-01')
            for mode in ['price','total']:
                v=entry[mode]
                self.assertLess(pd.Timestamp(v['snapshot']),january)
                self.assertEqual(len(v['ranked'])+len(v['gaps']),v['members'])
                self.assertEqual([r['return'] for r in v['ranked']],sorted([r['return'] for r in v['ranked']],reverse=True))
                for r in v['ranked']:
                    self.assertLess(pd.Timestamp(r['rankingEnd']),january)
    def test_all_available_daily_curves_share_exact_session_dates(self):
        for entry in self.data['years'].values():
            self.assertLessEqual(entry['dates'][-1],self.data['asOf'])
            for mode in ['price','total']:
                for curve in entry[mode]['curves'].values():
                    if 'issue' in curve:continue
                    self.assertEqual(len(curve['values']),len(entry['dates']))
                    self.assertTrue(all(np.isfinite(x) and x>0 for x in curve['values']))
    def test_watchlist_has_ten_named_companies_and_sourced_sectors(self):
        for mode in ['price','total']:
            watch=self.data['watchlist'][mode]
            self.assertEqual(len(watch['ranked']),10)
            for row in watch['ranked']:
                self.assertTrue(row['company'])
                self.assertNotIn('Unknown',row['sector'])

if __name__=='__main__':unittest.main()
