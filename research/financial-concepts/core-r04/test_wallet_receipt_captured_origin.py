import sqlite3,tempfile,unittest,json
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_manifest import _EXPECTED
from wallet_receipt_current_evidence import _EXPECTED_CURRENT
from wallet_receipt_current_file_fixture import write_original_fixture
from wallet_receipt_origin_panel import _EXPECTED as ORIGIN
from wallet_receipt_origin_content import _PINS
from wallet_receipt_captured_origin import captured_origin_panel
class CapturedOriginTests(unittest.TestCase):
    def setUp(self):
        self.m=json.dumps(_EXPECTED,separators=(",",":")).encode("ascii")
        self.w=json.dumps(["lmh-revocation-fixture",1,"fixture-review-a",3,"not-revoked",12,18,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2"],separators=(",",":")).encode("ascii")
        self.a=json.dumps(["lmh-clock-fixture",1,"fixture-review-a",3,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2","6166229e5e94286f85e53adbb2cac8c4d32565db14441f7d7ec64b4607b764f9",[[1,"fixture-observed",14],[2,"fixture-observed",15],[3,"fixture-observed",18]]],separators=(",",":")).encode("ascii")
    def panel(self,p,e,o,pins=_PINS):
        return captured_origin_panel(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=self.m,witness_bytes=self.w,clock_bytes=self.a,fixture_path=p,anchor_path=e,origin_evidence=o,claimed_pins=pins,locale="th")
    def test_unknown(self):self.assertEqual(self.panel(None,None,None)["category"],"hold")
    def test_actual_once_per_file(self):
        from unittest.mock import patch
        from wallet_receipt_current_file_fixture import read_original_fixture
        try:tmp=tempfile.TemporaryDirectory()
        except OSError:self.skipTest("local temporary filesystem not writable")
        with tmp as d:
            p,a=Path(d)/"mutable.sqlite",Path(d)/"anchor.sqlite"
            for path in (p,a):write_original_fixture(path,_EXPECTED_CURRENT)
            with patch("wallet_receipt_captured_origin.read_original_fixture",wraps=read_original_fixture) as m:
                self.assertEqual(self.panel(p,a,ORIGIN)["category"],"review");self.assertEqual(m.call_count,2)
            with closing(sqlite3.connect(a)) as db:db.execute("UPDATE fixture_current SET generation=2");db.commit()
            self.assertEqual(self.panel(p,a,ORIGIN)["category"],"hold")
if __name__=="__main__":unittest.main()
