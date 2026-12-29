import unittest
from dataclasses import replace
from wallet_receipt_fixture import Receipt
from wallet_receipt_scope import scoped_receipt_review
class ScopedReceiptTests(unittest.TestCase):
    def setUp(self):self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
    def review(self,history,r=None):
        q=r or self.r;return scoped_receipt_review(q,q.wallet,q.asset,q.context,history)
    def test_unseen(self):self.assertEqual(self.review(set()),"fixture-receipt-observed")
    def test_exact_duplicate_no_mutation(self):
        h={("fixture-wallet","TEST","fixture-context","fixture-event")};self.assertEqual(self.review(h),"duplicate-observation");self.assertEqual(len(h),1)
    def test_conflict_each_scope(self):
        for h in ({("fixture-other","TEST","fixture-context","fixture-event")},{("fixture-wallet","TEST-B","fixture-context","fixture-event")},{("fixture-wallet","TEST","fixture-other","fixture-event")}):
            self.assertEqual(self.review(h),"event-scope-conflict")
    def test_different_event(self):self.assertEqual(self.review({("fixture-wallet","TEST","fixture-context","fixture-old")}),"fixture-receipt-observed")
    def test_invalid_history_or_evidence(self):
        self.assertEqual(self.review({"fixture-event"}),"invalid")
        self.assertEqual(self.review(set(),replace(self.r,source="client")),"unverified")
if __name__=="__main__":unittest.main()
