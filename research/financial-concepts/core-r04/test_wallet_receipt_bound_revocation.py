import unittest,json
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_manifest import _EXPECTED
from wallet_receipt_bound_revocation import bound_revocation_panel
class BoundWitnessTests(unittest.TestCase):
    def setUp(self):
        self.m=json.dumps(_EXPECTED,separators=(",",":")).encode("ascii")
        self.w=json.dumps(["lmh-revocation-fixture",1,"fixture-review-a",3,"not-revoked",12,18,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2"],separators=(",",":")).encode("ascii")
    def panel(self,w,m=None,t=15):
        return bound_revocation_panel(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=self.m if m is None else m,observed_tick=t,witness_bytes=w,locale="en")
    def test_positive(self):self.assertEqual(self.panel(self.w)["category"],"review")
    def test_wrong_manifest(self):self.assertEqual(self.panel(self.w,m=self.m+b" ")["category"],"hold")
    def test_wrong_witness(self):
        for w in [self.w+b" ",self.w.replace(b"not-revoked",b"revoked"),self.w.replace(b"fixture-review-a",b"fixture-review-b")]:self.assertEqual(self.panel(w)["category"],"hold")
    def test_bad_type_and_cap(self):
        for w in [None,self.w.decode(),b" "*1025]:self.assertEqual(self.panel(w)["category"],"hold")
        self.assertEqual(self.panel(self.w,m=b" "*1025)["category"],"hold")
    def test_expiration_neutral(self):self.assertEqual(self.panel(self.w,t=19),self.panel(None))
if __name__=="__main__":unittest.main()
