import unittest
from wallet_receipt_fixture import Receipt
from wallet_receipt_chronology import chronological_review
class ChronologyTests(unittest.TestCase):
    def setUp(self):self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
    def review(self,h,n):return chronological_review(self.r,self.r.wallet,self.r.asset,self.r.context,h,n)
    def old(self,n=1,event="fixture-old"):return (n,"fixture-wallet","TEST","fixture-context",event)
    def test_contiguous_candidate(self):
        h=[self.old()];self.assertEqual(self.review(h,2),"fixture-chronology-review-only");self.assertEqual(len(h),1)
    def test_gap_and_old(self):
        self.assertEqual(self.review([self.old()],3),"chronology-gap");self.assertEqual(self.review([self.old()],1),"chronology-hold")
    def test_duplicate_scope_precedes(self):self.assertEqual(self.review([self.old(event="fixture-event")],2),"duplicate-observation")
    def test_invalid_history(self):
        for h in ([self.old(2),self.old(1)],[(1,"fixture-wallet","BTC","fixture-context","fixture-old")],[self.old(True)]):
            self.assertEqual(self.review(h,3),"invalid")
    def test_history_conflict(self):self.assertEqual(self.review([self.old(1),self.old(2)],3),"history-conflict")
    def test_bound(self):
        self.assertEqual(self.review([self.old()]*1001,1002),"invalid");self.assertEqual(self.review([],True),"invalid")
if __name__=="__main__":unittest.main()
