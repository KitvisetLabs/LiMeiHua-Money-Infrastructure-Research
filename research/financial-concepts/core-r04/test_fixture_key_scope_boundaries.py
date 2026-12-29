import unittest
from datetime import date
from bridge_gate_fixture import BridgeGate,BridgeIntent
from gateway_fixture import GatewayFixture,Invoice
from airdrop_claim_fixture import AirdropFixture
from token_fixture import classify as token
from plugin_adapter_fixture import classify as plugin
class ShapeKeyTests(unittest.TestCase):
    def test_bridge_unhashable(self):
        g=BridgeGate({},{});self.assertEqual(g.evaluate([],{},provider_available=True),"invalid-intent");self.assertFalse(g.view([])["fixture_marker"])
    def test_bridge_alias(self):
        i=BridgeIntent("transfer-fixture-real","chain-fixture-a","chain-fixture-b","asset-fixture-a",1,"recipient-fixture-a")
        g=BridgeGate({"transfer-fixture-alias":i},{})
        self.assertEqual(g.evaluate("transfer-fixture-alias","proof-fixture-x",provider_available=True),"invalid-intent")
    def test_gateway_unhashable(self):
        g=GatewayFixture({},{});self.assertEqual(g.evaluate([],{},provider_available=True),"unknown-invoice");self.assertFalse(g.view([])["fixture_reconciled"])
    def test_gateway_alias(self):
        i=Invoice("invoice-fixture-real","merchant-fixture-a",1,"asset-fixture-a","fixture-network")
        g=GatewayFixture({"invoice-fixture-alias":i},{})
        self.assertEqual(g.evaluate("invoice-fixture-alias","event-fixture-x",provider_available=True),"unknown-invoice")
    def test_airdrop_shape(self):
        g=AirdropFixture({},{});self.assertFalse(g.view([],{})["fixture_reserved"]);self.assertEqual(g.reserve([],{},None,date.today(),consent=True,provider_available=True),"invalid-request")
    def test_token_protection(self):self.assertEqual(token(None,None,provider_available=True)["state"],"invalid-intent")
    def test_plugin_protection(self):self.assertEqual(plugin(None,None,expected_request=[],adapter_available=True)["state"],"fixture-access-denied")
