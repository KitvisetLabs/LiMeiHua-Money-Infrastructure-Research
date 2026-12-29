import unittest
from dataclasses import replace
from wallet_receipt_fixture import Receipt
from wallet_receipt_panel import receipt_panel
class ReceiptPanelTests(unittest.TestCase):
    def setUp(self):self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
    def panel(self,r=None,seen=frozenset(),locale="th-TH"):
        return receipt_panel(r or self.r,"fixture-wallet","TEST",seen,locale=locale)
    def test_observed_never_credit(self):
        out=self.panel();self.assertEqual(out["state"],"fixture-receipt-observed")
        for k in ("real_transfer","identity_verified","credit_authorized","retry_authorized"):self.assertIs(out[k],False)
    def test_no_raw_receipt(self):
        out=self.panel();self.assertEqual(set(out),{"state","locale","fallback","message","real_transfer","identity_verified","credit_authorized","retry_authorized"})
        self.assertNotIn("fixture-event",str(out));self.assertNotIn("fixture-wallet",str(out));self.assertNotIn("TEST",str(out))
    def test_scope_duplicate(self):
        self.assertEqual(self.panel(replace(self.r,context="wrong"))["state"],"scope-mismatch")
        self.assertEqual(self.panel(seen={"fixture-event"})["state"],"duplicate-observation")
    def test_unverified_pending_invalid(self):
        for key,val,state in (("source","client","unverified"),("status","pending","pending-review"),("units",True,"invalid"),("mode","live","unsupported")):
            self.assertEqual(self.panel(replace(self.r,**{key:val}))["state"],state)
    def test_locale_fallback(self):
        o=self.panel(locale="zz");self.assertEqual(o["locale"],"en");self.assertTrue(o["fallback"])
if __name__=="__main__":unittest.main()
