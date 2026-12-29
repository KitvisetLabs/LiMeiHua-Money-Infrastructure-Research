import unittest
from unittest.mock import patch
from wallet_receipt_purpose_window import purpose_window_panel
WINDOW=("fixture-purpose-window",1,"fixture-review-a",3,14,18,"fixture-not-revoked")
class PurposeWindowTests(unittest.TestCase):
    def test_missing_wrong_revoked_expired(self):
        with patch("wallet_receipt_purpose_window.content_purpose_panel") as fn:
            for w,t in [(None,17),(WINDOW,True),(WINDOW,13),(WINDOW,19),(WINDOW,None),((*WINDOW[:-1],"revoked"),17),((WINDOW[0],True,*WINDOW[2:]),17),((*WINDOW[:3],2,*WINDOW[4:]),17)]:
                out=purpose_window_panel(None,None,0,purpose_window=w,review_tick=t)
                self.assertEqual(out["category"],"hold");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_exact_bounds_forward(self):
        with patch("wallet_receipt_purpose_window.content_purpose_panel",return_value={"category":"review","simultaneous_state_verified":False}) as fn:
            for t in (14,18):
                out=purpose_window_panel(None,None,0,purpose_window=WINDOW,review_tick=t,requested_scope="synthetic-sequential-review")
                self.assertFalse(out["simultaneous_state_verified"])
            self.assertEqual(fn.call_count,2)
class ActualPurposeWindowTests(unittest.TestCase):
    def test_actual_expiry_and_unbound_tick(self):
        import tempfile
        from pathlib import Path
        from test_wallet_receipt_scoped_window import ScopedWindowTests, ORIGIN, _EXPECTED_CURRENT, _PINS, write_original_fixture, Receipt
        from wallet_receipt_purpose_panel import _SCOPE
        f=ScopedWindowTests();f.setUp()
        expected=b'["lmh-purpose-fixture",1,"fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint","synthetic-sequential-review"]'
        try:tmp=tempfile.TemporaryDirectory()
        except OSError:self.skipTest("local temporary filesystem not writable")
        with tmp as d:
            p,a=Path(d)/"mutable.sqlite",Path(d)/"anchor.sqlite"
            for path in (p,a):write_original_fixture(path,_EXPECTED_CURRENT)
            r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
            h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th",purpose_bytes=expected,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review")
            with patch("wallet_receipt_captured_origin.read_original_fixture") as read:
                out=purpose_window_panel(r,h,2,purpose_window=WINDOW,review_tick=19,**kwargs)
                self.assertEqual(out["category"],"hold");read.assert_not_called()
            for tick in (14,18):
                out=purpose_window_panel(r,h,2,purpose_window=WINDOW,review_tick=tick,**kwargs)
                self.assertEqual(out["category"],"review");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
if __name__=="__main__":unittest.main()
