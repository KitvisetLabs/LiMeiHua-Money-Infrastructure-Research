import unittest,json
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_manifest import _EXPECTED
from wallet_receipt_clock_sequence import clock_panel
class ClockTests(unittest.TestCase):
    def setUp(self):
        self.m=json.dumps(_EXPECTED,separators=(",",":")).encode("ascii")
        self.w=json.dumps(["lmh-revocation-fixture",1,"fixture-review-a",3,"not-revoked",12,18,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2"],separators=(",",":")).encode("ascii")
    def panel(self,seq):
        return clock_panel(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=self.m,witness_bytes=self.w,clock_evidence=seq,locale="en")
    def test_positive_equal_and_advance(self):
        self.assertEqual(self.panel((("fixture-observed",14),("fixture-observed",14),("fixture-observed",18)))["category"],"review")
    def test_prior_floor(self):self.assertEqual(self.panel((("fixture-observed",13),))["category"],"hold")
    def test_rollback_not_cured(self):self.assertEqual(self.panel((("fixture-observed",17),("fixture-observed",15),("fixture-observed",18)))["category"],"hold")
    def test_unavailable_unknown(self):
        for status in ["unavailable","unknown"]:self.assertEqual(self.panel(((status,None),("fixture-observed",18)))["category"],"hold")
    def test_invalid_tick_and_size(self):
        for seq in [(),(("fixture-observed",True),),(("fixture-observed",19),),(("fixture-observed",14),)*17]:self.assertEqual(self.panel(seq)["category"],"hold")
    def test_neutral(self):self.assertEqual(self.panel(None),self.panel((("fixture-observed",13),)))
if __name__=="__main__":unittest.main()
