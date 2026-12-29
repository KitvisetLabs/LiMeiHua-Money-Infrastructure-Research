import unittest
from unittest.mock import patch
from wallet_receipt_sequence_content import sequence_content_panel
from test_wallet_receipt_ordered_sequence import SEQ,R
CONTENT=b'["lmh-receipt-sequence",1,[[1,"fixture-event",3,18],[2,"fixture-event",3,18]]]'
class SequenceContentTests(unittest.TestCase):
    def test_missing_and_changed_content(self):
        with patch("wallet_receipt_sequence_content.ordered_receipt_panel") as fn:
            for v,cat in ((None,"unavailable"),(bytearray(CONTENT),"hold"),(CONTENT+b" ","hold"),(CONTENT.replace(b'[2,',b'[1,'),"hold"),(CONTENT.replace(b',3,18',b',4,19'),"hold"),(CONTENT.replace(b'fixture-event',b'fixture-other'),"hold")):
                out=sequence_content_panel(R,[],2,sequence_bytes=v)
                self.assertEqual(out["category"],cat);self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_exact_forwards_independent_sequence(self):
        with patch("wallet_receipt_sequence_content.ordered_receipt_panel",return_value={"category":"review","fresh_generation_verified":False}) as fn:
            out=sequence_content_panel(R,[],2,sequence_bytes=CONTENT,receipt_sequence=SEQ)
            self.assertFalse(out["fresh_generation_verified"]);fn.assert_called_once_with(R,[],2,locale=None,receipt_sequence=SEQ)
    def test_actual_later_generation_old_content_and_changed_sequence(self):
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
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th",purpose_bytes=expected,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review",purpose_window=WINDOW,review_tick=18,receiver_context=RECEIVER,phase_bytes=PHASE,receipt_generation=GEN,observations=OBS,review_kind="synthetic-repeated-review",reference=REFERENCE)
            old=sequence_content_panel(R,h,2,sequence_bytes=CONTENT,receipt_sequence=SEQ,**kwargs)
            self.assertEqual(old["category"],"review")
            for path in (p,a):
                with closing(sqlite3.connect(path)) as db:db.execute("UPDATE fixture_current SET generation=4");db.commit()
            newseq=((1,"fixture-event",4,19),(2,"fixture-event",4,19))
            with patch("wallet_receipt_captured_origin.read_original_fixture") as read:
                missing=sequence_content_panel(R,h,2,sequence_bytes=None,receipt_sequence=newseq,**kwargs)
                self.assertEqual(missing["category"],"unavailable");read.assert_not_called()
                changed=sequence_content_panel(R,h,2,sequence_bytes=CONTENT,receipt_sequence=newseq,**kwargs)
                self.assertEqual(changed["category"],"hold");read.assert_not_called()
            stale=sequence_content_panel(R,h,2,sequence_bytes=CONTENT,receipt_sequence=SEQ,**kwargs)
            self.assertEqual(stale["category"],"hold")
            for out in (old,missing,changed,stale):
                self.assertFalse(out["fresh_generation_verified"]);self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
if __name__=="__main__":unittest.main()
