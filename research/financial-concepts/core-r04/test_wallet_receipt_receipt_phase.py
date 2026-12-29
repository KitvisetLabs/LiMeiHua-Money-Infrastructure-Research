import unittest
from unittest.mock import patch
from wallet_receipt_receipt_phase import receipt_phase_panel
from test_wallet_receipt_receipt_generation import GEN,R
PHASE=b'["lmh-receipt-phase-fixture",1,"fixture-wallet","fixture-event","fixture-context",3,18,"fixture-observed"]'
class ReceiptPhaseTests(unittest.TestCase):
    def test_altered_phase(self):
        with patch("wallet_receipt_receipt_phase.receipt_generation_panel") as fn:
            for v in (None,bytearray(PHASE),PHASE+b" ",PHASE.replace(b"observed",b"settled"),PHASE.replace(b",3,18",b",2,18"),PHASE.replace(b"fixture-event",b"fixture-other")):
                out=receipt_phase_panel(R,[],2,phase_bytes=v)
                self.assertEqual(out["category"],"hold");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_actual_fixture_phase_and_generation(self):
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
                for phase,gen in ((PHASE.replace(b"observed",b"settled"),GEN),(PHASE,(*GEN[:3],2,18))):
                    out=receipt_phase_panel(R,h,2,phase_bytes=phase,receipt_generation=gen,**kwargs)
                    self.assertEqual(out["category"],"hold");read.assert_not_called()
                    self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            out=receipt_phase_panel(R,h,2,phase_bytes=PHASE,receipt_generation=GEN,**kwargs)
            self.assertEqual(out["category"],"review");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
if __name__=="__main__":unittest.main()
