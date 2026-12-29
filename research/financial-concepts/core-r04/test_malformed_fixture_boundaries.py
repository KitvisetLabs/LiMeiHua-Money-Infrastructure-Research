import unittest
from dataclasses import replace
from wallet_receipt_fixture import Receipt,receipt_state
from worldapp_context_fixture import Context,classify as world
from node_status_fixture import Observation,classify as node
from ubi_period_fixture import Request,classify as ubi
class MalformedBoundaryTests(unittest.TestCase):
    def test_wallet_shape(self):
        self.assertEqual(receipt_state(None,"fixture-wallet","TEST",set()),"invalid")
        w=Receipt("fixture","fixture-wallet",None,"TEST",1,"independent-fixture","observed","fixture-context")
        self.assertEqual(receipt_state(w,"fixture-wallet","TEST",set()),"invalid")
        self.assertEqual(receipt_state(w,None,"TEST",set()),"invalid")
    def test_wallet_seen(self):
        w=Receipt("fixture","fixture-wallet","fixture-event","TEST",1,"independent-fixture","observed","fixture-context")
        self.assertEqual(receipt_state(w,"fixture-wallet","TEST",None),"invalid")
        self.assertEqual(receipt_state(w,"fixture-wallet","TEST",set()),"fixture-receipt-observed")
    def test_world_shape(self):
        self.assertEqual(world(None,"fixture-s","read",1),"unsupported")
        c=Context("fixture","fixture-s","read","independent-fixture","observed",0,3,True)
        self.assertEqual(world(c,None,"read",1),"unsupported")
        self.assertEqual(world(c,"fixture-s","read",1),"fixture-context-observed")
    def test_node_shape(self):
        self.assertEqual(node(None,"fixture-node"),"unsupported")
        self.assertEqual(node([None],"fixture-node"),"invalid-status")
        o=Observation(None,"fixture-node","fixture","independent-fixture","pending",1)
        self.assertEqual(node([o],"fixture-node"),"invalid-status")
    def test_node_valid(self):
        o=Observation("fixture-event","fixture-node","fixture","independent-fixture","pending",1)
        self.assertEqual(node([o],"fixture-node"),"fixture-pending")
        self.assertEqual(node([o],None),"unsupported")
    def test_ubi_shape(self):
        self.assertEqual(ubi(None,("fixture-s","fixture-c","fixture-p"),set()),"unsupported")
        r=Request("fixture","fixture-s","fixture-c","fixture-p","fixture-context-observed",True,("fixture-c","fixture-p"))
        self.assertEqual(ubi(r,None,set()),"unsupported")
        self.assertEqual(ubi(r,("fixture-s","fixture-c","fixture-p"),None),"unsupported")
        self.assertEqual(ubi(r,("fixture-s","fixture-c","fixture-p"),set()),"fixture-period-candidate")
