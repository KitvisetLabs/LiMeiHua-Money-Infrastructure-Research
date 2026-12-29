import unittest
from dataclasses import replace
from wallet_receipt_fixture import Receipt
from wallet_receipt_versioned_panel import render_versioned_status,versioned_panel
class PanelTests(unittest.TestCase):
    def setUp(self):
        self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
        self.h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
    def panel(self,r=None,locale="th",domain="lmh-wallet-fixture"):
        return versioned_panel(r or self.r,self.h,2,coverage="synthetic-complete",domain=domain,version=1,locale=locale)
    def test_review_only(self):
        a=self.panel();self.assertEqual(a["category"],"review");self.assertFalse(a["credit_authorized"])
    def test_holds_same_neutral_copy(self):
        a=self.panel(r=replace(self.r,units=6));b=self.panel(domain="other")
        self.assertEqual(a,b);self.assertEqual(a["category"],"hold")
    def test_no_raw_detail(self):
        a=self.panel();self.assertEqual(set(a),{"category","locale","fallback","message","real_transfer","credit_authorized","identity_verified","retry_authorized"});self.assertNotIn("fixture-wallet",str(a))
    def test_forged_state(self):
        r=dict(state="fixture-versioned-commitment-review-only",real_transfer=False,credit_authorized=True,identity_verified=False,retry_authorized=False)
        self.assertEqual(render_versioned_status(r)["category"],"unavailable")
        r["credit_authorized"]=False;r["raw"]="secret";self.assertEqual(render_versioned_status(r)["category"],"unavailable")
    def test_unknown(self):
        r=dict(state=[],real_transfer=False,credit_authorized=False,identity_verified=False,retry_authorized=False)
        self.assertEqual(render_versioned_status(r)["category"],"unavailable")
    def test_fallback(self):
        a=self.panel(locale="zz");self.assertTrue(a["fallback"]);self.assertEqual(a["locale"],"en")
if __name__=="__main__":unittest.main()
