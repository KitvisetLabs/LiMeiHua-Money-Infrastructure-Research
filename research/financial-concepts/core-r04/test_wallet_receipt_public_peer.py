import unittest,json
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_manifest import _EXPECTED
from wallet_receipt_current_evidence import _EXPECTED_CURRENT
from wallet_receipt_current_snapshot import fixture_snapshot
from wallet_receipt_public_peer import public_peer_panel,public_peer_status
class PublicPeerTests(unittest.TestCase):
    def setUp(self):
        self.m=json.dumps(_EXPECTED,separators=(",",":")).encode("ascii")
        self.w=json.dumps(["lmh-revocation-fixture",1,"fixture-review-a",3,"not-revoked",12,18,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2"],separators=(",",":")).encode("ascii")
        self.a=json.dumps(["lmh-clock-fixture",1,"fixture-review-a",3,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2","6166229e5e94286f85e53adbb2cac8c4d32565db14441f7d7ec64b4607b764f9",[[1,"fixture-observed",14],[2,"fixture-observed",15],[3,"fixture-observed",18]]],separators=(",",":")).encode("ascii")
        self.e=("fixture-current","fixture-review-a",3,18,"not-revoked","53141df24792d2ecf1c6a578d182948cbcb6888f25267fe1623506721f345857")
    def panel(self,e,s=None,other=None):
        return public_peer_panel(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=self.m,witness_bytes=self.w,clock_bytes=self.a,independent_snapshot=fixture_snapshot(_EXPECTED_CURRENT) if s is None else s,left_snapshot=fixture_snapshot(e),right_snapshot=fixture_snapshot(e) if other is None else other,locale="en")
    def change(self,i,v):
        a=list(self.e);a[i]=v;return tuple(a)
    def test_positive(self):
        a=self.panel(self.e);self.assertEqual(a["category"],"review");self.assertFalse(a["real_transfer"])
    def test_neutral_distinct_causes(self):
        e=self.change(2,2)
        a=self.panel(e);self.assertEqual(a,self.panel(self.e,b"bad"));self.assertEqual(a,self.panel(self.e,other=fixture_snapshot(e)));self.assertEqual(a["category"],"hold")
    def test_no_private_fields(self):
        a=self.panel(self.e);self.assertEqual(set(a),{"category","locale","fallback","message","real_transfer","credit_authorized","identity_verified","retry_authorized"})
    def test_unknown_or_invalid(self):
        d={"naive_peer_agreement_marker":True,"strict_local_review_marker":True,"actual_action":True,"real_transfer":False,"identity_verified":False}
        self.assertEqual(public_peer_status(d)["category"],"unavailable");self.assertEqual(public_peer_status(None)["category"],"unavailable")
    def test_impossible_diagnostic(self):
        d={"naive_peer_agreement_marker":False,"strict_local_review_marker":True,"actual_action":False,"real_transfer":False,"identity_verified":False}
        self.assertEqual(public_peer_status(d)["category"],"unavailable")
if __name__=="__main__":unittest.main()
