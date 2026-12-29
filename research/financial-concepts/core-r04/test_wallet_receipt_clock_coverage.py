import unittest,json
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_manifest import _EXPECTED
from wallet_receipt_clock_coverage import coverage_clock_panel
class ClockCoverageTests(unittest.TestCase):
    def setUp(self):
        self.m=json.dumps(_EXPECTED,separators=(",",":")).encode("ascii")
        self.w=json.dumps(["lmh-revocation-fixture",1,"fixture-review-a",3,"not-revoked",12,18,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2"],separators=(",",":")).encode("ascii")
        self.rows=((1,"fixture-observed",14),(2,"fixture-observed",15),(3,"fixture-observed",18))
    def panel(self,seq):
        return coverage_clock_panel(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=self.m,witness_bytes=self.w,clock_records=seq,locale="th")
    def test_positive(self):self.assertEqual(self.panel(self.rows)["category"],"review")
    def test_partial_and_restart_suffix(self):
        for rows in [self.rows[1:],self.rows[:2],self.rows[::2]]:self.assertEqual(self.panel(rows)["category"],"hold")
    def test_duplicate_reorder(self):
        for rows in [(self.rows[0],self.rows[0],self.rows[2]),self.rows[::-1]]:self.assertEqual(self.panel(rows)["category"],"hold")
    def test_bool_and_wrong_scope(self):self.assertEqual(self.panel(((True,"fixture-observed",14),)+self.rows[1:])["category"],"hold")
    def test_complete_but_adverse(self):self.assertEqual(self.panel((self.rows[0],(2,"unknown",None),self.rows[2]))["category"],"hold")
    def test_ordinal_only_not_content(self):
        self.assertEqual(self.panel(((1,"fixture-observed",14),(2,"fixture-observed",14),(3,"fixture-observed",18)))["category"],"review")
if __name__=="__main__":unittest.main()
