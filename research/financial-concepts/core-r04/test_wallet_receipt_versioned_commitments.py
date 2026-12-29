import unittest
from dataclasses import replace
from wallet_receipt_fixture import Receipt
from wallet_receipt_versioned_commitments import versioned_review,versioned_digest
class VersionedTests(unittest.TestCase):
    def setUp(self):
        self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
        self.h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
    def review(self,r=None,h=None,domain="lmh-wallet-fixture",version=1,**kwargs):
        return versioned_review(r or self.r,self.h if h is None else h,2,coverage="synthetic-complete",domain=domain,version=version,**kwargs)
    def test_match(self):
        out=self.review();self.assertEqual(out["state"],"fixture-versioned-commitment-review-only");self.assertFalse(out["credit_authorized"])
    def test_wrong_version_domain_role(self):
        for kw in ({"domain":"other"},{"version":2},{"version":True},{"history_role":"candidate"},{"candidate_role":"history"}):
            self.assertEqual(self.review(**kw)["state"],"commitment-domain-review")
    def test_domain_separates_same_payload(self):
        x={"synthetic":True};self.assertNotEqual(versioned_digest(x,domain="lmh-wallet-fixture",role="history",version=1),versioned_digest(x,domain="lmh-wallet-fixture",role="candidate",version=1))
    def test_candidate(self):self.assertEqual(self.review(r=replace(self.r,units=7))["state"],"candidate-commitment-mismatch")
    def test_history(self):self.assertEqual(self.review(h=[(1,"fixture-wallet","TEST","fixture-context","fixture-other")])["state"],"digest-mismatch")
    def test_no_authority(self):
        self.assertEqual(set(self.review()),{"state","real_transfer","credit_authorized","identity_verified","retry_authorized"})
if __name__=="__main__":unittest.main()
