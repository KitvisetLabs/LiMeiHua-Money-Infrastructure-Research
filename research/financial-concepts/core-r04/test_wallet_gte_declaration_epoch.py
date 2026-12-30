import unittest
from hashlib import sha256
from unittest.mock import patch
from wallet_gte_declaration_epoch import epoch_bytes,observe_epoch
class GteDeclarationEpochTests(unittest.TestCase):
    def test_independent_epoch_expected(self):
        neutral={"observation":"hold","simultaneous_state":None,"authority":False}
        later=epoch_bytes(2);fixed=sha256(later).hexdigest();old=epoch_bytes(1)
        with patch("wallet_gte_declaration_epoch.observe_receipt",return_value=neutral) as read:
            self.assertEqual(observe_epoch(None,None,None,None,None,old,fixed,1),neutral)
            self.assertEqual(observe_epoch(None,None,None,None,None,old,sha256(old).hexdigest(),2),neutral)
            for wrong in (True,"2",None):
                self.assertEqual(observe_epoch(None,None,None,None,None,later,fixed,wrong),neutral)
            read.assert_not_called()
            self.assertEqual(observe_epoch(None,None,None,None,None,later,fixed,2),neutral)
            read.assert_called_once()
