import unittest
from hashlib import sha256
from unittest.mock import patch
from wallet_gte_purpose_receipt import purpose_bytes,observe_receipt
class GtePurposeReceiptTests(unittest.TestCase):
    def test_declaration_before_reader(self):
        neutral={"observation":"hold","simultaneous_state":None,"authority":False}
        raw=purpose_bytes();fixed=sha256(raw).hexdigest()
        with patch("wallet_gte_purpose_receipt.observe",return_value=neutral) as read:
            for wrong in (raw+b' ',raw.replace(b'sequential',b'simultaneous'),raw.replace(b'v1',b'v2')):
                self.assertEqual(observe_receipt(None,None,None,None,None,wrong,fixed),neutral)
                self.assertEqual(observe_receipt(None,None,None,None,None,wrong,sha256(wrong).hexdigest()),neutral)
            read.assert_not_called()
            self.assertEqual(observe_receipt(None,None,None,None,None,raw,fixed),neutral)
            read.assert_called_once()
