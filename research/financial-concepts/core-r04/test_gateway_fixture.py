from dataclasses import replace
import unittest
from gateway_fixture import Invoice,FixtureEvidence,GatewayFixture
class GatewayTests(unittest.TestCase):
    def setUp(self):
        self.i=Invoice("invoice-fixture-1","merchant-fixture-1",100,"fixture-unit","fixture-network")
        self.e=FixtureEvidence("event-fixture-1",self.i.invoice_id,self.i.merchant_id,100,self.i.asset,self.i.network,"synthetic-asserted")
    def fixture(self,p=None):return GatewayFixture({self.i.invoice_id:self.i},{self.e.event_id:self.e if p is None else p})
    def check(self,g,available=True):return g.evaluate(self.i.invoice_id,self.e.event_id,provider_available=available)
    def test_missing_provider(self):
        g=self.fixture();self.assertEqual(self.check(g,False),"evidence-unavailable");self.assertFalse(g.view(self.i.invoice_id)["fixture_reconciled"])
    def test_unverified(self):
        g=self.fixture(replace(self.e,assertion="unknown"));self.assertEqual(self.check(g),"unverified")
    def test_wrong_dependencies(self):
        for field in ("merchant_id","invoice_id","asset","network"):
            g=self.fixture(replace(self.e,**{field:"wrong"}));self.assertEqual(self.check(g),"context-mismatch");self.assertEqual(len(g.accepted),0)
    def test_under_over(self):
        for amount in (99,101):
            g=self.fixture(replace(self.e,amount_minor=amount));self.assertEqual(self.check(g),"amount-mismatch")
    def test_invalid_amount(self):
        for amount in (True,0,-1,100.0):
            self.assertEqual(self.check(self.fixture(replace(self.e,amount_minor=amount))),"invalid-amount")
    def test_exact_then_duplicate(self):
        g=self.fixture();self.assertEqual(self.check(g),"fixture-reconciled");self.assertEqual(self.check(g),"duplicate");self.assertEqual(len(g.accepted),1)
    def test_no_real_side_effect(self):
        g=self.fixture();self.check(g);v=g.view(self.i.invoice_id)
        self.assertFalse(v["actual_payment_verified"]);self.assertFalse(v["actual_webhook_sent"])
    def test_unknown_invoice(self):
        self.assertEqual(self.fixture().evaluate("invoice-fixture-unknown",self.e.event_id,provider_available=True),"unknown-invoice")
if __name__=="__main__":unittest.main()
