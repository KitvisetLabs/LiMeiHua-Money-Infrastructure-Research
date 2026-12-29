import unittest,json
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_manifest import _EXPECTED
from wallet_receipt_clock_content import clock_content_panel
class ContentTests(unittest.TestCase):
    def setUp(self):
        self.m=json.dumps(_EXPECTED,separators=(",",":")).encode("ascii")
        self.w=json.dumps(["lmh-revocation-fixture",1,"fixture-review-a",3,"not-revoked",12,18,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2"],separators=(",",":")).encode("ascii")
        self.a=["lmh-clock-fixture",1,"fixture-review-a",3,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2","6166229e5e94286f85e53adbb2cac8c4d32565db14441f7d7ec64b4607b764f9",[[1,"fixture-observed",14],[2,"fixture-observed",15],[3,"fixture-observed",18]]]
    def enc(self):return json.dumps(self.a,separators=(",",":")).encode("ascii")
    def panel(self,x,m=None,w=None):
        return clock_content_panel(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=self.m if m is None else m,witness_bytes=self.w if w is None else w,clock_bytes=x,locale="th")
    def test_positive(self):self.assertEqual(self.panel(self.enc())["category"],"review")
    def test_monotone_mutation(self):
        self.a[6][1][2]=14;self.assertEqual(self.panel(self.enc())["category"],"hold")
    def test_unavailable(self):
        self.a[6][1][1:]=["unknown",None];self.assertEqual(self.panel(self.enc())["category"],"hold")
    def test_manifest_witness_bound(self):
        self.assertEqual(self.panel(self.enc(),m=self.m+b" ")["category"],"hold");self.assertEqual(self.panel(self.enc(),w=self.w+b" ")["category"],"hold")
    def test_neutral_missing(self):self.assertEqual(self.panel(None),self.panel(self.enc()+b" "))
if __name__=="__main__":unittest.main()
