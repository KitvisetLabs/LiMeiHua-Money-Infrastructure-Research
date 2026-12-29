import unittest
from dataclasses import replace
from wallet_receipt_fixture import Receipt,receipt_state
from wallet_receipt_panel import receipt_panel
class GrammarTests(unittest.TestCase):
    def setUp(self):self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
    def state(self,r,seen=frozenset()):
        return receipt_state(r,r.wallet,r.asset,seen,r.context)
    def test_valid_boundary(self):
        self.assertEqual(self.state(replace(self.r,event="fixture-"+"a"*64,units=2**63-1)),"fixture-receipt-observed")
    def test_invalid_event(self):
        for v in ("fixture-","fixture-A\n","fixture-ก","fixture-"+"a"*65):
            self.assertEqual(self.state(replace(self.r,event=v)),"invalid")
    def test_context_wallet_asset(self):
        for k,v in (("context","other"),("wallet","fixture-"),("asset","BTC"),("asset","TEST-ก")):
            self.assertEqual(self.state(replace(self.r,**{k:v})),"invalid")
    def test_bound_and_seen(self):
        self.assertEqual(self.state(replace(self.r,units=2**63)),"invalid");self.assertEqual(self.state(self.r,{"not-fixture"}),"invalid")
    def test_redaction_on_reject(self):
        rr=replace(self.r,event="fixture-ก")
        out=receipt_panel(rr,rr.wallet,rr.asset,set(),expected_context=rr.context)
        self.assertEqual(out["state"],"invalid");self.assertNotIn("fixture-ก",str(out));self.assertFalse(out["credit_authorized"])
if __name__=="__main__":unittest.main()
