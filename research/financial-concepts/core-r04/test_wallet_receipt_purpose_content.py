import unittest
from unittest.mock import patch
from wallet_receipt_purpose_content import content_purpose_panel
from wallet_receipt_purpose_panel import _SCOPE
class ContentPurposeTests(unittest.TestCase):
    def test_changed_bytes_zero_reads(self):
        expected=b'["lmh-purpose-fixture",1,"fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint","synthetic-sequential-review"]'
        with patch("wallet_receipt_purpose_content.purpose_panel") as fn:
            for data in (None,bytearray(expected),expected+b" ",expected.replace(b"research",b"marketing"),expected.replace(b"reviewer",b"other"),expected.replace(b"offline",b"external"),expected.replace(b"sequential",b"simultaneous")):
                result=content_purpose_panel(None,None,0,purpose_scope=_SCOPE,purpose_bytes=data)
                self.assertEqual(result["category"],"hold");self.assertFalse(result["simultaneous_state_verified"]);self.assertFalse(result["real_transfer"])
            fn.assert_not_called()
    def test_exact_bytes_forward_only(self):
        expected=b'["lmh-purpose-fixture",1,"fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint","synthetic-sequential-review"]'
        with patch("wallet_receipt_purpose_content.purpose_panel",return_value={"category":"review","simultaneous_state_verified":False}) as fn:
            out=content_purpose_panel(None,[],0,purpose_scope=_SCOPE,purpose_bytes=expected,requested_scope="synthetic-sequential-review")
            self.assertFalse(out["simultaneous_state_verified"])
            fn.assert_called_once_with(None,[],0,purpose_scope=_SCOPE,locale=None,requested_scope="synthetic-sequential-review")
class ActualContentPurposeTests(unittest.TestCase):
    def test_exact_content_separate_wrong_context(self):
        import tempfile
        from pathlib import Path
        from test_wallet_receipt_scoped_window import ScopedWindowTests, ORIGIN, _EXPECTED_CURRENT, _PINS, write_original_fixture, Receipt
        f=ScopedWindowTests();f.setUp()
        expected=b'["lmh-purpose-fixture",1,"fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint","synthetic-sequential-review"]'
        try:tmp=tempfile.TemporaryDirectory()
        except OSError:self.skipTest("local temporary filesystem not writable")
        with tmp as d:
            p,a=Path(d)/"mutable.sqlite",Path(d)/"anchor.sqlite"
            for path in (p,a):write_original_fixture(path,_EXPECTED_CURRENT)
            r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
            h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
            kwargs=dict(coverage="synthetic-complete",manifest_bytes=f.m,witness_bytes=f.w,clock_bytes=f.a,fixture_path=p,anchor_path=a,origin_evidence=ORIGIN,claimed_pins=_PINS,window_bytes=f.fixture(),locale="th",purpose_bytes=expected)
            with patch("wallet_receipt_captured_origin.read_original_fixture") as read:
                for scope,request in (((_SCOPE[0],"other",_SCOPE[2]),"synthetic-sequential-review"),(_SCOPE,"simultaneous")):
                    out=content_purpose_panel(r,h,2,purpose_scope=scope,requested_scope=request,**kwargs)
                    self.assertEqual(out["category"],"hold");self.assertFalse(out["simultaneous_state_verified"])
                read.assert_not_called()
            out=content_purpose_panel(r,h,2,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review",**kwargs)
            self.assertEqual(out["category"],"review");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
if __name__=="__main__":unittest.main()
