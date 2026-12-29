import unittest,json
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_manifest import _EXPECTED
from wallet_receipt_current_evidence import _EXPECTED_CURRENT
from wallet_receipt_current_snapshot import fixture_snapshot,snapshot_panel
class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.m=json.dumps(_EXPECTED,separators=(",",":")).encode("ascii")
        self.w=json.dumps(["lmh-revocation-fixture",1,"fixture-review-a",3,"not-revoked",12,18,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2"],separators=(",",":")).encode("ascii")
        self.a=json.dumps(["lmh-clock-fixture",1,"fixture-review-a",3,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2","6166229e5e94286f85e53adbb2cac8c4d32565db14441f7d7ec64b4607b764f9",[[1,"fixture-observed",14],[2,"fixture-observed",15],[3,"fixture-observed",18]]],separators=(",",":")).encode("ascii")
        self.e=("fixture-current","fixture-review-a",3,18,"not-revoked","53141df24792d2ecf1c6a578d182948cbcb6888f25267fe1623506721f345857")
    def panel(self,e,s=None):
        return snapshot_panel(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=self.m,witness_bytes=self.w,clock_bytes=self.a,independent_snapshot=fixture_snapshot(_EXPECTED_CURRENT) if s is None else s,submitted_current=e,locale="en")
    def change(self,i,v):
        a=list(self.e);a[i]=v;return tuple(a)
    def test_positive(self):self.assertEqual(self.panel(self.e)["category"],"review")
    def test_offline_or_unknown(self):
        for e in [None,self.change(0,"unavailable"),self.change(4,"unknown"),self.change(4,"revoked")]:self.assertEqual(self.panel(e)["category"],"hold")
    def test_time_mismatch(self):
        for t in [17,19,True]:self.assertEqual(self.panel(self.change(3,t))["category"],"hold")
    def test_scope_gen_digest(self):
        for i,v in [(1,"fixture-other"),(2,2),(5,"0"*64)]:self.assertEqual(self.panel(self.change(i,v))["category"],"hold")
    def test_no_authority(self):
        a=self.panel(self.e)
        for k in ["real_transfer","credit_authorized","identity_verified","retry_authorized"]:self.assertFalse(a[k])
    def test_corrupt_snapshot(self):self.assertEqual(self.panel(self.e,b"invalid")["category"],"hold")
    def test_co_rollback(self):
        e=self.change(2,2);self.assertEqual(self.panel(e,fixture_snapshot(e))["category"],"hold")
    def test_snapshot_reopened(self):self.assertEqual(self.panel(self.e,fixture_snapshot(self.e))["category"],"review")
if __name__=="__main__":unittest.main()

