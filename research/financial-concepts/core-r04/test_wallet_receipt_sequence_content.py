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
if __name__=="__main__":unittest.main()
