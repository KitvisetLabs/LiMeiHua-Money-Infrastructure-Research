import unittest
from unittest.mock import patch
from wallet_receipt_purpose_panel import purpose_panel,_SCOPE
class PurposeTests(unittest.TestCase):
    def test_wrong_scope_zero_reads(self):
        with patch("wallet_receipt_purpose_panel.scoped_window_panel") as fn:
            for scope in (None,["fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint"],("other",*_SCOPE[1:]),(_SCOPE[0],"other",_SCOPE[2]),(*_SCOPE[:2],"other")):
                result=purpose_panel(None,None,0,purpose_scope=scope)
                self.assertEqual(result["category"],"hold")
                self.assertFalse(result["simultaneous_state_verified"])
                self.assertNotIn("fixture",result["message"])
            fn.assert_not_called()
    def test_exact_forward_only(self):
        with patch("wallet_receipt_purpose_panel.scoped_window_panel",return_value={"category":"review","simultaneous_state_verified":False,"real_transfer":False}) as fn:
            result=purpose_panel(None,[],0,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review")
            self.assertFalse(result["simultaneous_state_verified"]);self.assertFalse(result["real_transfer"])
            fn.assert_called_once_with(None,[],0,locale=None,requested_scope="synthetic-sequential-review")
class ActualPurposeTests(unittest.TestCase):
    def test_actual_fixture_and_wrong_recipient(self):
        import tempfile
        from pathlib import Path
        from test_wallet_receipt_scoped_window import ScopedWindowTests, ORIGIN, _EXPECTED_CURRENT, _PINS, write_original_fixture, Receipt
        f=ScopedWindowTests();f.setUp()
        try:tmp=tempfile.TemporaryDirectory()
        except OSError:self.skipTest("local temporary filesystem not writable")
        with tmp as d:
            p,a=Path(d)/"mutable.sqlite",Path(d)/"anchor.sqlite"
            for path in (p,a):write_original_fixture(path,_EXPECTED_CURRENT)
            r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
            h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th")
            with patch("wallet_receipt_captured_origin.read_original_fixture") as read:
                out=purpose_panel(r,h,2,purpose_scope=(_SCOPE[0],"wrong",_SCOPE[2]),requested_scope="synthetic-sequential-review",**kwargs)
                self.assertEqual(out["category"],"hold");read.assert_not_called()
            out=purpose_panel(r,h,2,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review",**kwargs)
            self.assertEqual(out["category"],"review");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            joint=purpose_panel(r,h,2,purpose_scope=_SCOPE,requested_scope="simultaneous",**kwargs)
            self.assertEqual(joint["category"],"hold");self.assertFalse(joint["simultaneous_state_verified"])
if __name__=="__main__":unittest.main()
