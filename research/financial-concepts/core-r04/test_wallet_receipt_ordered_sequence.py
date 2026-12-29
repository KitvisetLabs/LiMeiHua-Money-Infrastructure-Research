import unittest
from unittest.mock import patch
from wallet_receipt_ordered_sequence import ordered_receipt_panel
from test_wallet_receipt_observation_reference import REFERENCE,OBS,R
SEQ=((1,"fixture-event",3,18),(2,"fixture-event",3,18))
class OrderedReceiptTests(unittest.TestCase):
    def test_order_duplicate_missing_type(self):
        with patch("wallet_receipt_ordered_sequence.observation_reference_panel") as fn:
            for seq in (None,SEQ[::-1],(SEQ[0],SEQ[0]),(SEQ[0],(2,"fixture-event",4,19)),((True,*SEQ[0][1:]),SEQ[1])):
                out=ordered_receipt_panel(R,[],2,receipt_sequence=seq)
                self.assertEqual(out["category"],"hold");self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_actual_sequence_reversal_duplicate(self):
        import tempfile
        from pathlib import Path
        from test_wallet_receipt_scoped_window import ScopedWindowTests, ORIGIN, _EXPECTED_CURRENT, _PINS, write_original_fixture
        from wallet_receipt_purpose_panel import _SCOPE
        from test_wallet_receipt_purpose_window import WINDOW
        from test_wallet_receipt_receiver_purpose import RECEIVER
        from test_wallet_receipt_receipt_phase import PHASE
        from test_wallet_receipt_receipt_generation import GEN
        f=ScopedWindowTests();f.setUp()
        expected=b'["lmh-purpose-fixture",1,"fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint","synthetic-sequential-review"]'
        try:tmp=tempfile.TemporaryDirectory()
        except OSError:self.skipTest("local temporary filesystem not writable")
        with tmp as d:
            p,a=Path(d)/"mutable.sqlite",Path(d)/"anchor.sqlite"
            for path in (p,a):write_original_fixture(path,_EXPECTED_CURRENT)
            h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th",purpose_bytes=expected,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review",purpose_window=WINDOW,review_tick=18,receiver_context=RECEIVER,phase_bytes=PHASE,receipt_generation=GEN,observations=OBS,review_kind="synthetic-repeated-review",reference=REFERENCE)
            with patch("wallet_receipt_captured_origin.read_original_fixture") as read:
                for seq in (SEQ[::-1],(SEQ[0],SEQ[0]),(SEQ[0],(3,"fixture-event",3,18)),(SEQ[0],(2,"fixture-other",3,18))):
                    out=ordered_receipt_panel(R,h,2,receipt_sequence=seq,**kwargs)
                    self.assertEqual(out["category"],"hold");read.assert_not_called();self.assertNotIn("fixture-other",out["message"])
            out=ordered_receipt_panel(R,h,2,receipt_sequence=SEQ,**kwargs)
            self.assertEqual(out["category"],"review");self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
if __name__=="__main__":unittest.main()
