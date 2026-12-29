import unittest
from unittest.mock import patch
from wallet_receipt_terminal_purpose import terminal_purpose_panel
from test_wallet_receipt_scoped_window import ScopedWindowTests
class TerminalPurposeTests(unittest.TestCase):
    def setUp(self):
        f=ScopedWindowTests();f.setUp();self.clock=f.a
    def test_older_in_window_and_wrong_content_hold(self):
        with patch("wallet_receipt_terminal_purpose.purpose_window_panel") as fn:
            for tick,data in ((14,self.clock),(19,self.clock),(True,self.clock),(18,None),(18,self.clock+b" "),(18,self.clock.replace(b",18]",b",14]"))):
                out=terminal_purpose_panel(None,None,0,review_tick=tick,clock_bytes=data)
                self.assertEqual(out["category"],"hold");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_terminal_exact_forward(self):
        with patch("wallet_receipt_terminal_purpose.purpose_window_panel",return_value={"category":"review","simultaneous_state_verified":False}) as fn:
            out=terminal_purpose_panel(None,[],0,review_tick=18,clock_bytes=self.clock)
            self.assertFalse(out["simultaneous_state_verified"])
            fn.assert_called_once_with(None,[],0,review_tick=18,clock_bytes=self.clock,locale=None)
class ActualTerminalPurposeTests(unittest.TestCase):
    def test_actual_bound_versus_prior_unbound(self):
        import tempfile
        from pathlib import Path
        from test_wallet_receipt_scoped_window import ORIGIN, _EXPECTED_CURRENT, _PINS, write_original_fixture, Receipt
        from wallet_receipt_purpose_panel import _SCOPE
        from wallet_receipt_purpose_window import purpose_window_panel
        from test_wallet_receipt_purpose_window import WINDOW
        f=ScopedWindowTests();f.setUp()
        expected=b'["lmh-purpose-fixture",1,"fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint","synthetic-sequential-review"]'
        try:tmp=tempfile.TemporaryDirectory()
        except OSError:self.skipTest("local temporary filesystem not writable")
        with tmp as d:
            p,a=Path(d)/"mutable.sqlite",Path(d)/"anchor.sqlite"
            for path in (p,a):write_original_fixture(path,_EXPECTED_CURRENT)
            r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
            h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th",purpose_bytes=expected,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review",purpose_window=WINDOW)
            prior=purpose_window_panel(r,h,2,review_tick=14,**kwargs)
            self.assertEqual(prior["category"],"review")
            with patch("wallet_receipt_captured_origin.read_original_fixture") as read:
                out=terminal_purpose_panel(r,h,2,review_tick=14,**kwargs)
                self.assertEqual(out["category"],"hold");read.assert_not_called()
            out=terminal_purpose_panel(r,h,2,review_tick=18,**kwargs)
            self.assertEqual(out["category"],"review")
            for result in (prior,out):
                self.assertFalse(result["simultaneous_state_verified"]);self.assertFalse(result["real_transfer"])
if __name__=="__main__":unittest.main()
