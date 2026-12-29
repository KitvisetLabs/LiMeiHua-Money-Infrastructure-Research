import unittest
from dataclasses import replace
from wallet_receipt_fixture import Receipt
from wallet_receipt_fixed_commitment import fixed_fixture_review,_EXPECTED
from wallet_receipt_expected_digest import fixture_history_digest
class FixedCommitmentTests(unittest.TestCase):
    def setUp(self):
        self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
        self.h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
    def review(self,h=None,r=None,coverage="synthetic-complete"):
        return fixed_fixture_review(r or self.r,self.h if h is None else h,2,coverage=coverage)
    def test_independent_expected(self):
        self.assertEqual(_EXPECTED,fixture_history_digest(self.h,self.r.wallet,self.r.asset,self.r.context));self.assertEqual(self.review()["state"],"fixture-digest-review-only")
    def test_changed_claim_history(self):self.assertEqual(self.review(h=[(1,"fixture-wallet","TEST","fixture-context","fixture-other")])["state"],"digest-mismatch")
    def test_changed_scope(self):self.assertEqual(self.review(r=replace(self.r,context="fixture-other"))["state"],"scope-mismatch")
    def test_partial(self):self.assertEqual(self.review(coverage="synthetic-partial")["state"],"history-coverage-hold")
    def test_no_export_authority(self):
        out=self.review();self.assertEqual(set(out),{"state","real_transfer","credit_authorized","identity_verified","retry_authorized"});self.assertFalse(out["identity_verified"]);self.assertFalse(out["credit_authorized"]);self.assertNotIn(_EXPECTED,str(out))
if __name__=="__main__":unittest.main()
