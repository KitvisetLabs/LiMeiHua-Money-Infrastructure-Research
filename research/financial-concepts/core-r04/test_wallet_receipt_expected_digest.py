import unittest
from wallet_receipt_fixture import Receipt
from wallet_receipt_expected_digest import fixture_history_digest,expected_history_review
class DigestTests(unittest.TestCase):
    def setUp(self):
        self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
        self.h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
        self.digest=fixture_history_digest(self.h,self.r.wallet,self.r.asset,self.r.context)
    def review(self,h=None,d=None,coverage="synthetic-complete",n=2):
        return expected_history_review(self.r,self.r.wallet,self.r.asset,self.r.context,self.h if h is None else h,n,coverage=coverage,expected_digest=self.digest if d is None else d)
    def test_exact_neutral(self):
        o=self.review();self.assertEqual(o["state"],"fixture-digest-review-only");self.assertFalse(o["credit_authorized"]);self.assertNotIn("digest",set(o));self.assertNotIn("fixture-old",str(o))
    def test_changed_history(self):
        self.assertEqual(self.review(h=[(1,"fixture-wallet","TEST","fixture-context","fixture-other")])["state"],"digest-mismatch")
    def test_changed_scope(self):
        bad=fixture_history_digest(self.h,self.r.wallet,"TEST-OTHER",self.r.context);self.assertEqual(self.review(d=bad)["state"],"digest-mismatch")
    def test_partial_before_digest(self):self.assertEqual(self.review(coverage="synthetic-partial")["state"],"history-coverage-hold")
    def test_invalid_expected(self):self.assertEqual(self.review(d="bad")["state"],"digest-unavailable")
    def test_gap_before_digest(self):self.assertEqual(self.review(n=3)["state"],"chronology-gap")
if __name__=="__main__":unittest.main()
