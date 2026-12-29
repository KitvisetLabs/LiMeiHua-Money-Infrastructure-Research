import sqlite3,tempfile,unittest,json
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_manifest import _EXPECTED
from wallet_receipt_current_evidence import _EXPECTED_CURRENT
from wallet_receipt_current_file_fixture import write_original_fixture
from wallet_receipt_file_current_panel import file_current_panel
class FilePanelTests(unittest.TestCase):
    def setUp(self):
        self.m=json.dumps(_EXPECTED,separators=(",",":")).encode("ascii")
        self.w=json.dumps(["lmh-revocation-fixture",1,"fixture-review-a",3,"not-revoked",12,18,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2"],separators=(",",":")).encode("ascii")
        self.a=json.dumps(["lmh-clock-fixture",1,"fixture-review-a",3,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2","6166229e5e94286f85e53adbb2cac8c4d32565db14441f7d7ec64b4607b764f9",[[1,"fixture-observed",14],[2,"fixture-observed",15],[3,"fixture-observed",18]]],separators=(",",":")).encode("ascii")
    def panel(self,p,e):
        return file_current_panel(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=self.m,witness_bytes=self.w,clock_bytes=self.a,fixture_path=p,independent_current=e,locale="th")
    def test_logic_positive(self):
        with patch("wallet_receipt_file_current_panel.read_original_fixture",return_value=_EXPECTED_CURRENT):self.assertEqual(self.panel(None,_EXPECTED_CURRENT)["category"],"review")
    def test_logic_missing_vs_mismatch(self):
        with patch("wallet_receipt_file_current_panel.read_original_fixture",return_value=None):a=self.panel(None,_EXPECTED_CURRENT)
        with patch("wallet_receipt_file_current_panel.read_original_fixture",return_value=_EXPECTED_CURRENT):b=self.panel(None,None)
        self.assertEqual(a,b);self.assertEqual(a["category"],"hold")
    def test_logic_co_rollback(self):
        old=list(_EXPECTED_CURRENT);old[2]=2;old=tuple(old)
        with patch("wallet_receipt_file_current_panel.read_original_fixture",return_value=old):self.assertEqual(self.panel(None,old)["category"],"hold")
    def test_actual_file_reopen_and_mutation(self):
        try:tmp=tempfile.TemporaryDirectory()
        except OSError:self.skipTest("local temporary filesystem not writable")
        with tmp as d:
            p=Path(d)/"fixture.sqlite";write_original_fixture(p,_EXPECTED_CURRENT)
            self.assertEqual(self.panel(p,_EXPECTED_CURRENT)["category"],"review")
            with closing(sqlite3.connect(p)) as writer:writer.execute("UPDATE fixture_current SET generation=2");writer.commit()
            a=self.panel(p,_EXPECTED_CURRENT);self.assertEqual(a["category"],"hold");self.assertEqual(a,self.panel(p,None))
if __name__=="__main__":unittest.main()
