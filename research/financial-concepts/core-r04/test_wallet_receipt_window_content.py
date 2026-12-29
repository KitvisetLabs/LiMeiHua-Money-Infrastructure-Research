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
from wallet_receipt_window_content import window_content_panel
class WindowContentTests(unittest.TestCase):
    def setUp(self):
        self.m=json.dumps(_EXPECTED,separators=(",",":")).encode("ascii")
        self.w=json.dumps(["lmh-revocation-fixture",1,"fixture-review-a",3,"not-revoked",12,18,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2"],separators=(",",":")).encode("ascii")
        self.a=json.dumps(["lmh-clock-fixture",1,"fixture-review-a",3,"276825d9c3e720e2a897da266aa65988a8e482e405f5cbb156a06c22b794a2e2","6166229e5e94286f85e53adbb2cac8c4d32565db14441f7d7ec64b4607b764f9",[[1,"fixture-observed",14],[2,"fixture-observed",15],[3,"fixture-observed",18]]],separators=(",",":")).encode("ascii")
    def panel(self,p,e,o,pins=_PINS,w=None):
        return window_content_panel(Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context"),[(1,"fixture-wallet","TEST","fixture-context","fixture-old")],2,coverage="synthetic-complete",manifest_bytes=self.m,witness_bytes=self.w,clock_bytes=self.a,fixture_path=p,anchor_path=e,origin_evidence=o,claimed_pins=pins,window_bytes=w,locale="th")
    def fixture(self):
        return json.dumps(["lmh-window-fixture",1,"fixture-review-a",3,"fixture-observed","fixture-mutable-a","fixture-anchor-b",*_PINS],separators=(",",":")).encode("ascii")
    def test_unknown_swapped(self):
        from unittest.mock import patch
        with patch("wallet_receipt_window_content.window_panel") as m:
            for w in (None,self.fixture()+b" ",self.fixture().replace(b"fixture-observed",b"unknown")):self.assertEqual(self.panel(None,None,ORIGIN,w=w)["category"],"hold")
            self.assertEqual(self.panel(None,None,ORIGIN,pins=_PINS[::-1],w=self.fixture())["category"],"hold")
            m.assert_not_called()
    def test_actual_positive_scope_only(self):
        try:tmp=tempfile.TemporaryDirectory()
        except OSError:self.skipTest("local temporary filesystem not writable")
        with tmp as d:
            p,a=Path(d)/"mutable.sqlite",Path(d)/"anchor.sqlite"
            for path in (p,a):write_original_fixture(path,_EXPECTED_CURRENT)
            self.assertEqual(self.panel(p,a,ORIGIN,w=self.fixture())["category"],"review")
if __name__=="__main__":unittest.main()
