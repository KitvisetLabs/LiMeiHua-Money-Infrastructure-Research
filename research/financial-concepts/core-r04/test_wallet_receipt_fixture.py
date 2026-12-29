import unittest
from dataclasses import replace
from wallet_receipt_fixture import Receipt, receipt_state

class WalletReceiptTests(unittest.TestCase):
    def setUp(self):
        self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
    def state(self,r=None,seen=frozenset()):
        return receipt_state(r or self.r,"fixture-wallet","TEST",seen)
    def test_baseline(self):
        self.assertEqual(self.state(),"fixture-receipt-observed")
    def test_claim_only(self):
        self.assertEqual(self.state(replace(self.r,source="client")),"unverified")
    def test_pending(self):
        self.assertEqual(self.state(replace(self.r,status="pending")),"pending-review")
    def test_scope(self):
        for key,val in [("wallet","fixture-other"),("asset","OTHER"),("context","wrong")]:
            self.assertEqual(self.state(replace(self.r,**{key:val})),"scope-mismatch")
    def test_invalid_amount(self):
        for v in [0,-1,True,1.5]:
            self.assertEqual(self.state(replace(self.r,units=v)),"invalid")
    def test_duplicate(self):
        seen={"fixture-event"}
        self.assertEqual(self.state(seen=seen),"duplicate-observation")
        self.assertEqual(seen,{"fixture-event"})
    def test_outside_fixture(self):
        self.assertEqual(self.state(replace(self.r,mode="production")),"unsupported")
