import unittest
from dataclasses import replace
from token_fixture import TokenIntent,TokenFixtureEvidence,classify
class TokenTest(unittest.TestCase):
    def setUp(self):
        self.i=TokenIntent("request-fixture-1","issuer-fixture-1","asset-fixture-1",100,2,"fixture-network")
        self.e=TokenFixtureEvidence(*self.i.__dict__.values(),"included","synthetic-asserted",1)
    def check(self,ev=None,**kw):
        return classify(self.i,self.e if ev is None else ev,**({"provider_available":True}|kw))
    def test_availability(self):self.assertEqual(self.check(provider_available=False)["state"],"evidence-unavailable")
    def test_stages_distinct(self):
        for stage,expected in (("pending","fixture-pending"),("broadcast","fixture-broadcast"),("included","fixture-inclusion-asserted"),("reorged","fixture-reorged")):
            r=self.check(replace(self.e,stage=stage));self.assertEqual(r["state"],expected);self.assertFalse(r["actual_asset_issued"])
    def test_missing_confirmation(self):self.assertEqual(self.check(replace(self.e,confirmations=0))["state"],"unverified-stage")
    def test_scope(self):
        for key in ("issuer","asset","request_id","network","amount_units","precision"):
            alt=101 if key=="amount_units" else 3 if key=="precision" else "wrong"
            self.assertEqual(self.check(replace(self.e,**{key:alt}))["state"],"context-mismatch")
    def test_unverified(self):self.assertEqual(self.check(replace(self.e,assertion="unverified"))["state"],"unverified")
    def test_bool_or_float(self):
        for amount in (True,100.0):
            self.assertEqual(self.check(replace(self.e,amount_units=amount))["state"],"invalid-evidence")
    def test_real_network_rejected(self):
        self.assertEqual(classify(replace(self.i,network="production"),self.e,provider_available=True)["state"],"invalid-intent")
    def test_no_chain(self):self.assertFalse(self.check()["actual_chain_verified"])
if __name__=="__main__":unittest.main()
