import unittest
from unittest.mock import patch
from wallet_gte_epoch_endpoint_linkage import observe_linkage
class GteEpochEndpointLinkageTests(unittest.TestCase):
    def test_mismatch_no_read(self):
        neutral={"observation":"hold","simultaneous_state":None,"authority":False}
        with patch("wallet_gte_epoch_endpoint_linkage.read_epoch",return_value=neutral) as read:
            for phase,epoch in (("later",1),("initial",2),("initial",True),(None,1),("later","2")):
                self.assertEqual(observe_linkage(None,None,None,None,phase,None,None,epoch),neutral)
            read.assert_not_called()
            self.assertEqual(observe_linkage(None,None,None,None,"later",None,None,2),neutral)
            read.assert_called_once()
