import unittest
from unittest.mock import patch
from wallet_receipt_terminal_purpose import terminal_purpose_panel
from test_wallet_receipt_scoped_window import ScopedWindowTests
class TerminalPurposeTests(unittest.TestCase):
    def setUp(self):
        f=ScopedWindowTests();f.setUp();self.clock=f.a
    def test_older_in_window_and_wrong_content_hold(self):
        with patch("wallet_receipt_terminal_purpose.purpose_window_panel") as fn:
            for tick,data in ((14,self.clock),(19,self.clock),(True,self.clock),(18,None),(18,self.clock+b" "),(18,self.clock.replace(b",18]",b",14]"))):
                out=terminal_purpose_panel(None,None,0,review_tick=tick,clock_bytes=data)
                self.assertEqual(out["category"],"hold");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_terminal_exact_forward(self):
        with patch("wallet_receipt_terminal_purpose.purpose_window_panel",return_value={"category":"review","simultaneous_state_verified":False}) as fn:
            out=terminal_purpose_panel(None,[],0,review_tick=18,clock_bytes=self.clock)
            self.assertFalse(out["simultaneous_state_verified"])
            fn.assert_called_once_with(None,[],0,review_tick=18,clock_bytes=self.clock,locale=None)
if __name__=="__main__":unittest.main()
