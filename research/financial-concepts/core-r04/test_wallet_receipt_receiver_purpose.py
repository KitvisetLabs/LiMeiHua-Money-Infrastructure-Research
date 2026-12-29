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
if __name__=="__main__":unittest.main()
