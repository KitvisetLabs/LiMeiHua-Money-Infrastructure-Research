import unittest
from unittest.mock import patch
from dataclasses import replace
from test_wallet_receipt_receiver_purpose import R
from wallet_receipt_receipt_generation import receipt_generation_panel
GEN=("fixture-wallet","fixture-event","fixture-context",3,18)
class ReceiptGenerationTests(unittest.TestCase):
    def test_wrong_generation_and_event(self):
        with patch("wallet_receipt_receipt_generation.receiver_purpose_panel") as fn:
            for r,g in ((R,None),(R,(*GEN[:3],2,18)),(R,(*GEN[:3],3,14)),(R,(*GEN[:3],True,18)),(replace(R,event="fixture-other"),GEN),(replace(R,wallet="fixture-other"),GEN)):
                out=receipt_generation_panel(r,[],2,receipt_generation=g)
                self.assertEqual(out["category"],"hold");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_exact_forward(self):
        with patch("wallet_receipt_receipt_generation.receiver_purpose_panel",return_value={"category":"review","simultaneous_state_verified":False}) as fn:
            out=receipt_generation_panel(R,[],2,receipt_generation=GEN,review_tick=18)
            self.assertFalse(out["simultaneous_state_verified"])
            fn.assert_called_once_with(R,[],2,locale=None,review_tick=18)
if __name__=="__main__":unittest.main()
