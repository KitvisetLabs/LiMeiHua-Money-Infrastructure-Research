import unittest,json
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_manifest import _EXPECTED
from wallet_receipt_revocation import revocation_panel
class RevocationTests(unittest.TestCase):
    def setUp(self):
        self.m=json.dumps(_EXPECTED,separators=(",",":"),ensure_ascii=True).encode("ascii")
        self.v=("fixture-review-a",3,"not-revoked",12,18)
    def panel(self,v,t=15,m=None):
        return revocation_panel(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=self.m if m is None else m,observed_tick=t,revocation_witness=v,locale="en")
    def test_positive(self):
        for t in (12,15,18):self.assertEqual(self.panel(self.v,t)["category"],"review")
    def test_absent_unknown_revoked(self):
        for v in [None,(),("fixture-review-a",3,"unknown",12,18),("fixture-review-a",3,"revoked",12,18)]:self.assertEqual(self.panel(v)["category"],"hold")
    def test_stale_restricted(self):
        for t in (11,19):self.assertEqual(self.panel(self.v,t)["category"],"hold")
    def test_scope_generation(self):
        for v in [("fixture-review-b",3,"not-revoked",12,18),("fixture-review-a",2,"not-revoked",12,18)]:self.assertEqual(self.panel(v)["category"],"hold")
    def test_independent_manifest(self):self.assertEqual(self.panel(self.v,m=b"bad")["category"],"hold")
    def test_neutral(self):
        self.assertEqual(self.panel(None),self.panel(self.v,19));self.assertFalse(self.panel(self.v)["identity_verified"])
if __name__=="__main__":unittest.main()
