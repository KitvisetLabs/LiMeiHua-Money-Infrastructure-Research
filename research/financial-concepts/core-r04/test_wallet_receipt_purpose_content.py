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
if __name__=="__main__":unittest.main()
