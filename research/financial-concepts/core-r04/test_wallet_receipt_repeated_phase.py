import unittest
from unittest.mock import patch
from wallet_receipt_repeated_phase import repeated_phase_panel
from test_wallet_receipt_receipt_phase import PHASE
from test_wallet_receipt_receipt_generation import GEN,R
OBS=((1,3,18,"fixture-observed"),(2,3,18,"fixture-observed"))
class RepeatedPhaseTests(unittest.TestCase):
    def test_fresh_claim_rejected_before_invocation(self):
        with patch("wallet_receipt_repeated_phase.receipt_phase_panel") as fn:
            for obs,kind in ((OBS,"synthetic-fresh-generation"),(None,"synthetic-repeated-review"),(((1,3,18,"fixture-observed"),(2,4,19,"fixture-observed")),"synthetic-repeated-review")):
                out=repeated_phase_panel(R,[],2,observations=obs,review_kind=kind)
                self.assertEqual(out["category"],"hold");self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["simultaneous_state_verified"])
            fn.assert_not_called()
    def test_actual_same_files_repeated_review(self):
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
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th",purpose_bytes=expected,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review",purpose_window=WINDOW,review_tick=18,receiver_context=RECEIVER,phase_bytes=PHASE,receipt_generation=GEN)
            with patch("wallet_receipt_captured_origin.read_original_fixture") as read:
                out=repeated_phase_panel(R,h,2,observations=OBS,review_kind="synthetic-fresh-generation",**kwargs)
                self.assertEqual(out["category"],"hold");read.assert_not_called()
            for repeat in range(2):
                out=repeated_phase_panel(R,h,2,observations=OBS,review_kind="synthetic-repeated-review",**kwargs)
                self.assertEqual(out["category"],"review");self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
    def test_actual_later_generation_not_verified_by_old_reference(self):
        import tempfile,sqlite3
        from contextlib import closing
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
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th",purpose_bytes=expected,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review",purpose_window=WINDOW,review_tick=18,receiver_context=RECEIVER,phase_bytes=PHASE,receipt_generation=GEN,observations=OBS,review_kind="synthetic-repeated-review")
            old=repeated_phase_panel(R,h,2,**kwargs)
            self.assertEqual(old["category"],"review")
            for path in (p,a):
                with closing(sqlite3.connect(path)) as db:db.execute("UPDATE fixture_current SET generation=4");db.commit()
            later=repeated_phase_panel(R,h,2,**kwargs)
            self.assertEqual(later["category"],"hold")
            for out in (old,later):
                self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
if __name__=="__main__":unittest.main()
