import unittest
from datetime import date,timedelta
from dataclasses import replace
from airdrop_claim_fixture import Entitlement,ClaimEvidence,AirdropFixture
class ClaimTests(unittest.TestCase):
    def setUp(self):
        self.day=date(2026,12,29);self.e=Entitlement("campaign-fixture-a","recipient-fixture-a",100,self.day)
        self.p=ClaimEvidence("proof-fixture-a",self.e.campaign,self.e.recipient,100,"synthetic-asserted")
    def gate(self,p=None):
        return AirdropFixture({(self.e.campaign,self.e.recipient):self.e},{self.p.proof_id:self.p if p is None else p})
    def call(self,g,**kw):
        p=dict(campaign=self.e.campaign,recipient=self.e.recipient,proof_id=self.p.proof_id,day=self.day,consent=True,provider_available=True)
        return g.reserve(**(p|kw))
    def test_consent_and_provider(self):
        g=self.gate();self.assertEqual(self.call(g,consent=False),"no-consent");self.assertEqual(self.call(g,provider_available=False),"evidence-unavailable")
        self.assertEqual(len(g.reservations),0)
    def test_expiry(self):self.assertEqual(self.call(self.gate(),day=self.day+timedelta(days=1)),"expired")
    def test_unverified(self):self.assertEqual(self.call(self.gate(replace(self.p,assertion="missing"))),"unverified")
    def test_scope(self):
        for field in ("campaign","recipient","amount_units"):
            g=self.gate(replace(self.p,**{field:101 if field=="amount_units" else "wrong"}))
            self.assertEqual(self.call(g),"scope-mismatch");self.assertEqual(len(g.reservations),0)
    def test_duplicate(self):
        g=self.gate();self.assertEqual(self.call(g),"reserved-fixture");self.assertEqual(self.call(g),"duplicate")
        self.assertEqual(len(g.reservations),1)
    def test_no_real_distribution(self):
        g=self.gate();self.call(g);r=g.view(self.e.campaign,self.e.recipient)
        self.assertFalse(r["actual_signature_verified"]);self.assertFalse(r["actual_distribution_authorized"])
    def test_unknown_recipient(self):self.assertEqual(self.call(self.gate(),recipient="recipient-fixture-other"),"unknown-entitlement")
if __name__=="__main__":unittest.main()
