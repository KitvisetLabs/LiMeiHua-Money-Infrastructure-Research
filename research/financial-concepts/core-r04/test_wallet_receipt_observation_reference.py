import unittest
from unittest.mock import patch
from wallet_receipt_observation_reference import observation_reference_panel
from test_wallet_receipt_repeated_phase import OBS,R
REFERENCE=("fixture-independent-observation","fixture-event",3,18,OBS)
class ObservationReferenceTests(unittest.TestCase):
    def test_missing_and_mismatch_before_invocation(self):
        with patch("wallet_receipt_observation_reference.repeated_phase_panel") as fn:
            for ref,obs,cat in ((None,OBS,"unavailable"),((*REFERENCE[:2],4,19,OBS),OBS,"hold"),(REFERENCE,None,"hold"),(("fixture-other",*REFERENCE[1:]),OBS,"hold")):
                out=observation_reference_panel(R,[],2,reference=ref,observations=obs)
                self.assertEqual(out["category"],cat);self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_exact_reference_forward(self):
        with patch("wallet_receipt_observation_reference.repeated_phase_panel",return_value={"category":"review","fresh_generation_verified":False}) as fn:
            out=observation_reference_panel(R,[],2,reference=REFERENCE,observations=OBS)
            self.assertFalse(out["fresh_generation_verified"])
            fn.assert_called_once_with(R,[],2,locale=None,observations=OBS)
    def test_actual_new_generation_missing_reference(self):
        import tempfile,sqlite3
        from contextlib import closing
        from pathlib import Path
        from test_wallet_receipt_scoped_window import ScopedWindowTests, ORIGIN, _EXPECTED_CURRENT, _PINS, write_original_fixture
        from test_wallet_receipt_purpose_panel import _SCOPE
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
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th",purpose_bytes=expected,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review",purpose_window=WINDOW,review_tick=18,receiver_context=RECEIVER,phase_bytes=PHASE,receipt_generation=GEN,observations=OBS,review_kind="synthetic-repeated-review")
            old=observation_reference_panel(R,h,2,reference=REFERENCE,**kwargs)
            self.assertEqual(old["category"],"review")
            for path in (p,a):
                with closing(sqlite3.connect(path)) as db:db.execute("UPDATE fixture_current SET generation=4");db.commit()
            with patch("wallet_receipt_captured_origin.read_original_fixture") as read:
                missing=observation_reference_panel(R,h,2,reference=None,**kwargs)
                self.assertEqual(missing["category"],"unavailable");read.assert_not_called()
                future=observation_reference_panel(R,h,2,reference=(*REFERENCE[:2],4,19,OBS),**kwargs)
                self.assertEqual(future["category"],"hold");read.assert_not_called()
            stale=observation_reference_panel(R,h,2,reference=REFERENCE,**kwargs)
            self.assertEqual(stale["category"],"hold")
            for out in (old,missing,future,stale):
                self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
if __name__=="__main__":unittest.main()
