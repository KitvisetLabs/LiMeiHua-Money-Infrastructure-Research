import unittest
from dataclasses import replace
from wallet_receipt_fixture import Receipt
from wallet_receipt_freshness import freshness_review
class FreshnessTests(unittest.TestCase):
    def setUp(self):
        self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
        self.h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
    def review(self,r=None,**kwargs):
        args=dict(coverage="synthetic-complete",domain="lmh-wallet-fixture",version=1,checkpoint_scope="fixture-review-a",checkpoint_generation=3,observed_tick=15);args.update(kwargs)
        return freshness_review(r or self.r,self.h,2,**args)
    def test_inside_and_boundaries(self):
        for tick in (10,15,20):self.assertEqual(self.review(observed_tick=tick)["state"],"fixture-versioned-commitment-review-only")
    def test_stale_future_and_bool(self):
        for tick in (9,21,True):self.assertEqual(self.review(observed_tick=tick)["state"],"freshness-hold")
    def test_old_checkpoint_new_tick(self):self.assertEqual(self.review(checkpoint_generation=2)["state"],"freshness-hold")
    def test_wrong_scope(self):self.assertEqual(self.review(checkpoint_scope="fixture-review-b")["state"],"freshness-hold")
    def test_correct_freshness_not_candidate(self):self.assertEqual(self.review(r=replace(self.r,units=7))["state"],"candidate-commitment-mismatch")
    def test_never_authority(self):
        self.assertTrue(all(self.review()[k] is False for k in ("real_transfer","credit_authorized","identity_verified","retry_authorized")))
if __name__=="__main__":unittest.main()
