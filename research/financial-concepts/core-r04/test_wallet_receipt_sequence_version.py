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
if __name__=="__main__":unittest.main()
