import unittest,json
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_digest import digest_panel
from wallet_receipt_checkpoint_manifest import _EXPECTED
class DigestTests(unittest.TestCase):
    def panel(self,m,t=15):
        return digest_panel(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=m,observed_tick=t,locale="en")
    def setUp(self):self.m=json.dumps(_EXPECTED,separators=(",",":"),ensure_ascii=True).encode("ascii")
    def test_positive(self):self.assertEqual(self.panel(self.m)["category"],"review")
    def test_noncanonical(self):self.assertEqual(self.panel(json.dumps(_EXPECTED).encode())["category"],"hold")
    def test_mutated(self):self.assertEqual(self.panel(self.m.replace(b"fixture-review-a",b"fixture-review-b"))["category"],"hold")
    def test_size_type(self):
        for m in [self.m.decode(), b" "*1025,None]:self.assertEqual(self.panel(m)["category"],"hold")
    def test_clock_separate(self):self.assertEqual(self.panel(self.m,21)["category"],"hold")
if __name__=="__main__":unittest.main()
