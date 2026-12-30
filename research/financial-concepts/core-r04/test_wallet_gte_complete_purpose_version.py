import unittest
from hashlib import sha256
from unittest.mock import patch
from wallet_gte_complete_purpose_version import envelope,observe_envelope,PURPOSE,VERSION
class GteCompletePurposeVersionTests(unittest.TestCase):
    def test_exact_purpose_version_before_read(self):
        neutral={"observation":"hold","simultaneous_state":None,"authority":False}
        raw=b"fixture";fixed=sha256(envelope("a","b",raw,"later",2,PURPOSE,VERSION)).hexdigest()
        with patch("wallet_gte_complete_purpose_version.observe_complete",return_value=neutral) as read:
            for purpose,version in ((None,1),("simultaneous-state",1),(PURPOSE,True),(PURPOSE,2),(PURPOSE,"1")):
                self.assertEqual(observe_envelope(None,None,"a",raw,"later",None,"b",2,purpose,version,fixed),neutral)
            self.assertEqual(observe_envelope(None,None,"c",raw,"later",None,"b",2,PURPOSE,1,fixed),neutral)
            read.assert_not_called()
            self.assertEqual(observe_envelope(None,None,"a",raw,"later",None,"b",2,PURPOSE,1,fixed),neutral)
            read.assert_called_once()
