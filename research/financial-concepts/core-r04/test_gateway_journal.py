import unittest,sqlite3,tempfile
from pathlib import Path
from dataclasses import replace
from gateway_fixture import Invoice,FixtureEvidence
from gateway_journal import GatewayJournal
class GatewayJournalTests(unittest.TestCase):
    def setUp(self):
        self.i=Invoice("invoice-fixture-1","merchant-fixture-1",100,"fixture-unit","fixture-network")
        self.e=FixtureEvidence("event-fixture-1",self.i.invoice_id,self.i.merchant_id,100,self.i.asset,self.i.network,"synthetic-asserted")
    def make(self,db=None,ev=None):
        if db is None:db=sqlite3.connect(":memory:");self.addCleanup(db.close)
        return GatewayJournal(db,{self.i.invoice_id:self.i},{self.e.event_id:self.e if ev is None else ev})
    def record(self,g,**kw):return g.record(self.i.invoice_id,self.e.event_id,**({"provider_available":True}|kw))
    def test_accept_and_pending_atomic(self):
        g=self.make();self.assertEqual(self.record(g),"fixture-reconciled");r=g.summary()
        self.assertEqual((r["accepted"],r["pending"],r["missing"],r["orphan"]),(1,1,0,0))
    def test_rollback_after_first_insert(self):
        g=self.make()
        with self.assertRaises(RuntimeError):self.record(g,fault_after_accept=True)
        r=g.summary();self.assertEqual((r["accepted"],r["pending"]),(0,0))
        self.assertEqual(self.record(g),"fixture-reconciled")
    def test_duplicate_no_second_outbox(self):
        g=self.make();self.record(g);self.assertEqual(self.record(g),"duplicate")
        self.assertEqual(g.summary()["pending"],1)
    def test_unavailable_no_mutation(self):
        g=self.make();self.assertEqual(self.record(g,provider_available=False),"evidence-unavailable")
        self.assertEqual(g.summary()["pending"],0)
    def test_wrong_amount_no_mutation(self):
        g=self.make(ev=replace(self.e,amount_minor=99));self.assertEqual(self.record(g),"amount-mismatch")
        self.assertEqual(g.summary()["accepted"],0)
    def test_preexisting_inconsistency_visible(self):
        g=self.make();g.db.execute("INSERT INTO fixture_gateway VALUES(?,?)",(self.i.invoice_id,self.e.event_id));g.db.commit()
        self.assertEqual(g.summary()["missing"],1)
    def test_no_actual_effect(self):
        g=self.make();self.record(g);self.assertFalse(g.summary()["actual_payment_verified"]);self.assertFalse(g.summary()["actual_webhook_sent"])
    def test_disk_reopen(self):
        with tempfile.TemporaryDirectory() as d:
            p=str(Path(d)/"fixture.sqlite");a=sqlite3.connect(p)
            try:self.record(self.make(a))
            finally:a.close()
            b=sqlite3.connect(p)
            try:
                g=self.make(b);self.assertEqual(self.record(g),"duplicate");self.assertEqual(g.summary()["pending"],1)
            finally:b.close()
if __name__=="__main__":unittest.main()
