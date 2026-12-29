import unittest
from unittest.mock import patch
from wallet_receipt_purpose_panel import purpose_panel,_SCOPE
class PurposeTests(unittest.TestCase):
    def test_wrong_scope_zero_reads(self):
        with patch("wallet_receipt_purpose_panel.scoped_window_panel") as fn:
            for scope in (None,["fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint"],("other",*_SCOPE[1:]),(_SCOPE[0],"other",_SCOPE[2]),(*_SCOPE[:2],"other")):
                result=purpose_panel(None,None,0,purpose_scope=scope)
                self.assertEqual(result["category"],"hold")
                self.assertFalse(result["simultaneous_state_verified"])
                self.assertNotIn("fixture",result["message"])
            fn.assert_not_called()
    def test_exact_forward_only(self):
        with patch("wallet_receipt_purpose_panel.scoped_window_panel",return_value={"category":"review","simultaneous_state_verified":False,"real_transfer":False}) as fn:
            result=purpose_panel(None,[],0,purpose_scope=_SCOPE,requested_scope="synthetic-sequential-review")
            self.assertFalse(result["simultaneous_state_verified"]);self.assertFalse(result["real_transfer"])
            fn.assert_called_once_with(None,[],0,locale=None,requested_scope="synthetic-sequential-review")
if __name__=="__main__":unittest.main()
