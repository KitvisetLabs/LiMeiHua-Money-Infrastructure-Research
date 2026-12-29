import unittest
from unittest.mock import patch
from wallet_receipt_sequence_version import sequence_version_panel
from test_wallet_receipt_sequence_content import CONTENT,SEQ,R
V2=b'["lmh-receipt-sequence",2,[[1,"fixture-event",4,19],[2,"fixture-event",4,19]]]'
class SequenceVersionTests(unittest.TestCase):
    def test_cross_version_and_unavailable(self):
        with patch("wallet_receipt_sequence_version.sequence_content_panel") as fn:
            for v,data,cat in ((2,V2,"unavailable"),(1,V2,"hold"),(2,CONTENT,"hold"),(True,CONTENT,"hold"),(2,None,"unavailable"),(2,V2+b" ","hold")):
                out=sequence_version_panel(R,[],2,sequence_version=v,sequence_bytes=data)
                self.assertEqual(out["category"],cat);self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_v1_exact_only(self):
        with patch("wallet_receipt_sequence_version.sequence_content_panel",return_value={"category":"review","fresh_generation_verified":False}) as fn:
            out=sequence_version_panel(R,[],2,sequence_version=1,sequence_bytes=CONTENT,receipt_sequence=SEQ)
            self.assertFalse(out["fresh_generation_verified"]);fn.assert_called_once_with(R,[],2,sequence_bytes=CONTENT,locale=None,receipt_sequence=SEQ)
    def test_actual_changed_files_v2_not_available(self):
        import tempfile,sqlite3
        from contextlib import closing
        from pathlib import Path
        from test_wallet_receipt_observation_reference import REFERENCE,OBS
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
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th",purpose_bytes=expected,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review",purpose_window=WINDOW,review_tick=18,receiver_context=RECEIVER,phase_bytes=PHASE,receipt_generation=GEN,observations=OBS,review_kind="synthetic-repeated-review",reference=REFERENCE,receipt_sequence=SEQ)
            old=sequence_version_panel(R,h,2,sequence_version=1,sequence_bytes=CONTENT,**kwargs)
            self.assertEqual(old["category"],"review")
            for path in (p,a):
                with closing(sqlite3.connect(path)) as db:db.execute("UPDATE fixture_current SET generation=4");db.commit()
            with patch("wallet_receipt_captured_origin.read_original_fixture") as read:
                new=sequence_version_panel(R,h,2,sequence_version=2,sequence_bytes=V2,**kwargs)
                self.assertEqual(new["category"],"unavailable");read.assert_not_called()
                cross=sequence_version_panel(R,h,2,sequence_version=1,sequence_bytes=V2,**kwargs)
                self.assertEqual(cross["category"],"hold");read.assert_not_called()
            stale=sequence_version_panel(R,h,2,sequence_version=1,sequence_bytes=CONTENT,**kwargs)
            self.assertEqual(stale["category"],"hold")
            for out in (old,new,cross,stale):
                self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
if __name__=="__main__":unittest.main()
