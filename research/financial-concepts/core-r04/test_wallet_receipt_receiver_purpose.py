import unittest
from unittest.mock import patch
from dataclasses import replace
from wallet_receipt_fixture import Receipt
from wallet_receipt_receiver_purpose import receiver_purpose_panel
RECEIVER=("fixture-local-reviewer","fixture-offline-endpoint","fixture-context",3,18)
R=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
class ReceiverPurposeTests(unittest.TestCase):
    def test_wrong_context_before_terminal(self):
        with patch("wallet_receipt_receiver_purpose.terminal_purpose_panel") as fn:
            for r,scope,t in [(R,None,18),(R,("other",*RECEIVER[1:]),18),(R,(*RECEIVER[:2],"other",*RECEIVER[3:]),18),(R,(*RECEIVER[:3],2,18),18),(R,RECEIVER,14),(replace(R,context="fixture-other"),RECEIVER,18)]:
                out=receiver_purpose_panel(r,[],2,receiver_context=scope,review_tick=t)
                self.assertEqual(out["category"],"hold");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_exact_scope_forward_only(self):
        with patch("wallet_receipt_receiver_purpose.terminal_purpose_panel",return_value={"category":"review","simultaneous_state_verified":False}) as fn:
            out=receiver_purpose_panel(R,[],2,receiver_context=RECEIVER,review_tick=18)
            self.assertFalse(out["simultaneous_state_verified"])
            fn.assert_called_once_with(R,[],2,locale=None,review_tick=18)
class ActualReceiverPurposeTests(unittest.TestCase):
    def test_valid_clock_wrong_receiver_actual(self):
        import tempfile
        from pathlib import Path
        from test_wallet_receipt_scoped_window import ScopedWindowTests, ORIGIN, _EXPECTED_CURRENT, _PINS, write_original_fixture
        from wallet_receipt_purpose_panel import _SCOPE
        from test_wallet_receipt_purpose_window import WINDOW
        f=ScopedWindowTests();f.setUp()
        expected=b'["lmh-purpose-fixture",1,"fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint","synthetic-sequential-review"]'
        try:tmp=tempfile.TemporaryDirectory()
        except OSError:self.skipTest("local temporary filesystem not writable")
        with tmp as d:
            p,a=Path(d)/"mutable.sqlite",Path(d)/"anchor.sqlite"
            for path in (p,a):write_original_fixture(path,_EXPECTED_CURRENT)
            h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th",purpose_bytes=expected,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review",purpose_window=WINDOW,review_tick=18)
            with patch("wallet_receipt_captured_origin.read_original_fixture") as read:
                for receipt,scope in ((R,("fixture-other",*RECEIVER[1:])),(replace(R,context="fixture-other"),RECEIVER),(R,(*RECEIVER[:3],2,18))):
                    out=receiver_purpose_panel(receipt,h,2,receiver_context=scope,**kwargs)
                    self.assertEqual(out["category"],"hold");read.assert_not_called()
                    self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            out=receiver_purpose_panel(R,h,2,receiver_context=RECEIVER,**kwargs)
            self.assertEqual(out["category"],"review");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
if __name__=="__main__":unittest.main()
