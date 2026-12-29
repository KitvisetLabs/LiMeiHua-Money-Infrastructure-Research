import unittest
from wallet_receipt_fixture import Receipt
from wallet_receipt_coverage import complete_history_review
class CoverageTests(unittest.TestCase):
    def setUp(self):self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
    def row(self,n):return (n,"fixture-wallet","TEST","fixture-context","fixture-old-"+str(n))
    def review(self,h,n,coverage):return complete_history_review(self.r,self.r.wallet,self.r.asset,self.r.context,h,n,coverage=coverage)
    def test_complete(self):self.assertEqual(self.review([self.row(1),self.row(2)],3,"synthetic-complete"),"fixture-complete-history-review-only")
    def test_empty_first(self):self.assertEqual(self.review([],1,"synthetic-complete"),"fixture-complete-history-review-only")
    def test_partial_hold(self):
        for v in ("synthetic-partial","unknown"):self.assertEqual(self.review([self.row(1)],2,v),"history-coverage-hold")
    def test_missing_beginning(self):self.assertEqual(self.review([self.row(2)],3,"synthetic-complete"),"history-coverage-conflict")
    def test_missing_internal(self):self.assertEqual(self.review([self.row(1),self.row(3)],4,"synthetic-complete"),"history-coverage-conflict")
    def test_reject_before_coverage(self):
        self.assertEqual(self.review([self.row(1)],3,"synthetic-complete"),"chronology-gap")
        self.assertEqual(self.review([],1,True),"invalid")
if __name__=="__main__":unittest.main()
