import unittest
from unittest.mock import patch
from wallet_receipt_purpose_window import purpose_window_panel
WINDOW=("fixture-purpose-window",1,"fixture-review-a",3,14,18,"fixture-not-revoked")
class PurposeWindowTests(unittest.TestCase):
    def test_missing_wrong_revoked_expired(self):
        with patch("wallet_receipt_purpose_window.content_purpose_panel") as fn:
            for w,t in [(None,17),(WINDOW,True),(WINDOW,13),(WINDOW,19),(WINDOW,None),((*WINDOW[:-1],"revoked"),17),((WINDOW[0],True,*WINDOW[2:]),17),((*WINDOW[:3],2,*WINDOW[4:]),17)]:
                out=purpose_window_panel(None,None,0,purpose_window=w,review_tick=t)
                self.assertEqual(out["category"],"hold");self.assertFalse(out["simultaneous_state_verified"]);self.assertFalse(out["real_transfer"])
            fn.assert_not_called()
    def test_exact_bounds_forward(self):
        with patch("wallet_receipt_purpose_window.content_purpose_panel",return_value={"category":"review","simultaneous_state_verified":False}) as fn:
            for t in (14,18):
                out=purpose_window_panel(None,None,0,purpose_window=WINDOW,review_tick=t,requested_scope="synthetic-sequential-review")
                self.assertFalse(out["simultaneous_state_verified"])
            self.assertEqual(fn.call_count,2)
if __name__=="__main__":unittest.main()
