import unittest
from dataclasses import replace
from wallet_receipt_fixture import Receipt
from wallet_receipt_fixed_candidate import fixed_candidate_review,candidate_digest,_EXPECTED_CANDIDATE
class CandidateTests(unittest.TestCase):
    def setUp(self):
        self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
        self.h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
    def review(self,r=None,h=None,n=2):
        return fixed_candidate_review(r or self.r,self.h if h is None else h,n,coverage="synthetic-complete")
    def test_positive_review_not_permission(self):
        self.assertEqual(candidate_digest(self.r,2),_EXPECTED_CANDIDATE);out=self.review();self.assertEqual(out["state"],"fixture-history-and-candidate-review-only")
        self.assertTrue(all(out[k] is False for k in ("real_transfer","identity_verified","credit_authorized","retry_authorized")))
    def test_changed_candidate(self):
        for k,v in (("event","fixture-new"),("units",6)):self.assertEqual(self.review(r=replace(self.r,**{k:v}))["state"],"candidate-commitment-mismatch")
    def test_history_mismatch_still(self):self.assertEqual(self.review(h=[(1,"fixture-wallet","TEST","fixture-context","fixture-other")])["state"],"digest-mismatch")
    def test_scope_before_commitment(self):self.assertEqual(self.review(r=replace(self.r,context="fixture-other"))["state"],"scope-mismatch")
    def test_sequence_before_commitment(self):self.assertEqual(self.review(n=3)["state"],"chronology-gap")
    def test_neutral_output(self):
        out=self.review();self.assertEqual(set(out),{"state","real_transfer","identity_verified","credit_authorized","retry_authorized"});self.assertNotIn(_EXPECTED_CANDIDATE,str(out))
if __name__=="__main__":unittest.main()
