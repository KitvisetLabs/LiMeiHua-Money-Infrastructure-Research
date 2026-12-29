import unittest,json
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_manifest import _EXPECTED
from wallet_receipt_current_evidence import _EXPECTED_CURRENT
from wallet_receipt_current_snapshot import fixture_snapshot
from wallet_receipt_peer_comparison import peer_comparison
class PeerTests(unittest.TestCase):
    def setUp(self):
        self.m=json.dumps(_EXPECTED,separators=(",",":")).encode("ascii")
        self.w=json.dumps(["lmh-revocation-fixture",1,"fixture-review-a",3,"not-revoked",12,18,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2"],separators=(",",":")).encode("ascii")
        self.a=json.dumps(["lmh-clock-fixture",1,"fixture-review-a",3,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2","6166229e5e94286f85e53adbb2cac8c4d32565db14441f7d7ec64b4607b764f9",[[1,"fixture-observed",14],[2,"fixture-observed",15],[3,"fixture-observed",18]]],separators=(",",":")).encode("ascii")
        self.e=("fixture-current","fixture-review-a",3,18,"not-revoked","53141df24792d2ecf1c6a578d182948cbcb6888f25267fe1623506721f345857")
    def panel(self,e,s=None,other=None):
        return peer_comparison(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=self.m,witness_bytes=self.w,clock_bytes=self.a,independent_snapshot=fixture_snapshot(_EXPECTED_CURRENT) if s is None else s,left_snapshot=fixture_snapshot(e),right_snapshot=fixture_snapshot(e) if other is None else other,locale="en")
    def change(self,i,v):
        a=list(self.e);a[i]=v;return tuple(a)
    def test_positive(self):
        a=self.panel(self.e);self.assertTrue(a["naive_peer_agreement_marker"]);self.assertTrue(a["strict_local_review_marker"]);self.assertFalse(a["actual_action"])
    def test_agree_old(self):
        e=self.change(2,2);a=self.panel(e);self.assertTrue(a["naive_peer_agreement_marker"]);self.assertFalse(a["strict_local_review_marker"])
    def test_co_rollback_all(self):
        e=self.change(2,2);a=self.panel(e,fixture_snapshot(e));self.assertTrue(a["naive_peer_agreement_marker"]);self.assertFalse(a["strict_local_review_marker"])
    def test_missing_independent(self):
        a=self.panel(self.e,b"bad");self.assertTrue(a["naive_peer_agreement_marker"]);self.assertFalse(a["strict_local_review_marker"])
    def test_different_peers(self):
        a=self.panel(self.e,other=fixture_snapshot(self.change(2,2)));self.assertFalse(a["naive_peer_agreement_marker"]);self.assertFalse(a["strict_local_review_marker"])
    def test_all_action_flags_false(self):
        a=self.panel(self.e)
        for k in ["actual_action","real_transfer","identity_verified"]:self.assertFalse(a[k])
if __name__=="__main__":unittest.main()
