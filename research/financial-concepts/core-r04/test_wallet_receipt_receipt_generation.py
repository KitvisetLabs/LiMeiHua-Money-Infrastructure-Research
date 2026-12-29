import unittest
from unittest.mock import patch
from dataclasses import replace
from test_wallet_receipt_receiver_purpose import R
from wallet_receipt_receipt_generation import receipt_generation_panel
GEN=("fixture-wallet","fixture-event","fixture-context",3,18)
class ReceiptGenerationTests(unittest.TestCase):
    def test_wrong_generation_and_event(self):
        with patch("wallet_receipt_receipt_generation.receiver_purpose_panel") as fn:
            for r,g in ((R,None),(R,(*GEN[:3],2,18)),(R,(*GEN[:3],3,14)),(R,(*GEN[:3],True,18)),(replace(R,event="fixture-other"),GEN),(replace(R,wallet="fixture-other"),GEN)):
                out=receipt_generation_panel(r,[],2,receipt_generation=g)
                self.assertEqual(out["category"],"hold");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_exact_forward(self):
        with patch("wallet_receipt_receipt_generation.receiver_purpose_panel",return_value={"category":"review","simultaneous_state_verified":False}) as fn:
            out=receipt_generation_panel(R,[],2,receipt_generation=GEN,review_tick=18)
            self.assertFalse(out["simultaneous_state_verified"])
            fn.assert_called_once_with(R,[],2,locale=None,review_tick=18)
class ActualReceiptGenerationTests(unittest.TestCase):
    def test_actual_stale_receipt_current_receiver(self):
        import tempfile
        from pathlib import Path
        from test_wallet_receipt_scoped_window import ScopedWindowTests, ORIGIN, _EXPECTED_CURRENT, _PINS, write_original_fixture
        from wallet_receipt_purpose_panel import _SCOPE
        from test_wallet_receipt_purpose_window import WINDOW
        from test_wallet_receipt_receiver_purpose import RECEIVER
        f=ScopedWindowTests();f.setUp()
        expected=b'["lmh-purpose-fixture",1,"fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint","synthetic-sequential-review"]'
        try:tmp=tempfile.TemporaryDirectory()
        except OSError:self.skipTest("local temporary filesystem not writable")
        with tmp as d:
            p,a=Path(d)/"mutable.sqlite",Path(d)/"anchor.sqlite"
            for path in (p,a):write_original_fixture(path,_EXPECTED_CURRENT)
            h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th",purpose_bytes=expected,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review",purpose_window=WINDOW,review_tick=18,receiver_context=RECEIVER)
            with patch("wallet_receipt_captured_origin.read_original_fixture") as read:
                for g in ((*GEN[:3],2,18),(*GEN[:3],3,14),(*GEN[:1],"fixture-other",*GEN[2:])):
                    out=receipt_generation_panel(R,h,2,receipt_generation=g,**kwargs)
                    self.assertEqual(out["category"],"hold");read.assert_not_called()
                    self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            out=receipt_generation_panel(R,h,2,receipt_generation=GEN,**kwargs)
            self.assertEqual(out["category"],"review");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
if __name__=="__main__":unittest.main()
