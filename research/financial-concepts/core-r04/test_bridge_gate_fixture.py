import unittest
from dataclasses import replace
from bridge_gate_fixture import BridgeIntent,DepositFixture,BridgeGate
class BridgeTests(unittest.TestCase):
    def setUp(self):
        self.i=BridgeIntent("transfer-fixture-1","chain-fixture-a","chain-fixture-b","asset-fixture-1",100,"recipient-fixture-1")
        self.p=DepositFixture("proof-fixture-1",*self.i.__dict__.values(),"included-asserted","synthetic-asserted")
    def gate(self,p=None,i=None):
        return BridgeGate({self.i.transfer_id:self.i if i is None else i},{self.p.proof_id:self.p if p is None else p})
    def check(self,g,available=True):return g.evaluate(self.i.transfer_id,self.p.proof_id,provider_available=available)
    def test_unavailable(self):self.assertEqual(self.check(self.gate(),False),"evidence-unavailable")
    def test_scope(self):
        for field in ("source_network","destination_network","transfer_id","asset","recipient","amount_units"):
            alt=101 if field=="amount_units" else "wrong"
            g=self.gate(replace(self.p,**{field:alt}));self.assertEqual(self.check(g),"context-mismatch");self.assertEqual(len(g.markers),0)
    def test_reorg(self):self.assertEqual(self.check(self.gate(replace(self.p,stage="reorged"))),"fixture-reorg-rejected")
    def test_pending(self):self.assertEqual(self.check(self.gate(replace(self.p,stage="pending"))),"not-included")
    def test_unverified(self):self.assertEqual(self.check(self.gate(replace(self.p,assertion="unknown"))),"unverified")
    def test_invalid_same_chain(self):self.assertEqual(self.check(self.gate(i=replace(self.i,destination_network=self.i.source_network))),"invalid-intent")
    def test_duplicate_and_no_release(self):
        g=self.gate();self.assertEqual(self.check(g),"fixture-marker-only");self.assertEqual(self.check(g),"duplicate")
        v=g.view(self.i.transfer_id);self.assertFalse(v["actual_deposit_verified"]);self.assertFalse(v["actual_release_authorized"])
if __name__=="__main__":unittest.main()
