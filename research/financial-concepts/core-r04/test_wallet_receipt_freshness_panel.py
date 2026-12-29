import unittest
from dataclasses import replace
from wallet_receipt_fixture import Receipt
from wallet_receipt_freshness_panel import freshness_panel
class FreshnessPanelTests(unittest.TestCase):
    def setUp(self):
        self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
        self.h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
    def panel(self,r=None,**kwargs):
        args=dict(coverage="synthetic-complete",domain="lmh-wallet-fixture",version=1,checkpoint_scope="fixture-review-a",checkpoint_generation=3,observed_tick=15,locale="th")
        args.update(kwargs);return freshness_panel(r or self.r,self.h,2,**args)
    def test_success_and_no_authority(self):
        a=self.panel();self.assertEqual(a["category"],"review");self.assertFalse(a["retry_authorized"]);self.assertFalse(a["credit_authorized"])
    def test_wrong_cause_same_view(self):
        a=self.panel(checkpoint_scope="fixture-review-b");b=self.panel(checkpoint_generation=2);c=self.panel(observed_tick=9);d=self.panel(r=replace(self.r,units=7))
        self.assertEqual(a,b);self.assertEqual(a,c);self.assertEqual(a,d);self.assertEqual(a["category"],"hold")
    def test_no_scope_tick_generation_export(self):
        a=self.panel();self.assertEqual(set(a),{"category","locale","fallback","message","real_transfer","credit_authorized","identity_verified","retry_authorized"})
    def test_independent_locale(self):
        a=self.panel(locale="en",checkpoint_scope="wrong");self.assertEqual(a["category"],"hold");self.assertEqual(a["locale"],"en")
    def test_partial(self):self.assertEqual(self.panel(coverage="synthetic-partial")["category"],"hold")
if __name__=="__main__":unittest.main()
